/*
 * AlphaAgentsBridge — NinjaScript strategy that bridges Python signals to NT8 execution.
 *
 * INSTALLATION:
 * 1. In NinjaTrader 8: Tools > Edit NinjaScript > Strategy > New
 * 2. Name it "AlphaAgentsBridge"
 * 3. Paste this code, press F5 to compile
 * 4. Apply to a chart of each instrument you trade (NQ, GC, RTY)
 * 5. Set the Account parameter to your prop firm account
 *
 * COMMUNICATION:
 * Python writes JSON order files to Documents/NinjaTrader 8/alpha_bridge/orders/
 * This strategy reads them, executes, and writes status to alpha_bridge/status/
 * Position snapshots are written to alpha_bridge/positions/ every 30 seconds.
 */

#region Using declarations
using System;
using System.IO;
using System.Collections.Generic;
using System.Collections.Concurrent;
using System.Linq;
using NinjaTrader.Cbi;
using NinjaTrader.Gui;
using NinjaTrader.Data;
using NinjaTrader.NinjaScript;
using NinjaTrader.NinjaScript.Strategies;
using Newtonsoft.Json;
#endregion

namespace NinjaTrader.NinjaScript.Strategies
{
    public class AlphaAgentsBridge : Strategy
    {
        // Bridge directories
        private string bridgeRoot;
        private string ordersDir;
        private string statusDir;
        private string positionsDir;
        private string barsDir;

        private FileSystemWatcher watcher;
        private ConcurrentQueue<string> pendingFiles = new ConcurrentQueue<string>();
        private Dictionary<string, string> activeSignals = new Dictionary<string, string>();
        private DateTime lastPositionWrite = DateTime.MinValue;
        private DateTime lastBarWrite = DateTime.MinValue;

        protected override void OnStateChange()
        {
            if (State == State.SetDefaults)
            {
                Description = "Alpha Agents Python Bridge - reads order JSONs, executes trades";
                Name = "AlphaAgentsBridge";
                Calculate = Calculate.OnBarClose;
                EntriesPerDirection = 1;
                EntryHandling = EntryHandling.AllEntries;
                IsExitOnSessionCloseStrategy = true;
                ExitOnSessionCloseSeconds = 60;  // flatten 60s before session close
                IsFillLimitOnTouch = false;
                IsUnmanaged = false;
                OrderFillResolution = OrderFillResolution.Standard;
                IsInstantiatedOnEachOptimizationIteration = false;
            }
            else if (State == State.Configure)
            {
                // Setup bridge directories
                bridgeRoot = Path.Combine(
                    Environment.GetFolderPath(Environment.SpecialFolder.MyDocuments),
                    "NinjaTrader 8", "alpha_bridge"
                );
                ordersDir = Path.Combine(bridgeRoot, "orders");
                statusDir = Path.Combine(bridgeRoot, "status");
                positionsDir = Path.Combine(bridgeRoot, "positions");
                barsDir = Path.Combine(bridgeRoot, "bars");

                Directory.CreateDirectory(ordersDir);
                Directory.CreateDirectory(statusDir);
                Directory.CreateDirectory(positionsDir);
                Directory.CreateDirectory(barsDir);
            }
            else if (State == State.DataLoaded)
            {
                // Start watching for order files
                watcher = new FileSystemWatcher(ordersDir, "*.json");
                watcher.Created += OnOrderFileCreated;
                watcher.EnableRaisingEvents = true;

                Print("AlphaAgentsBridge: Watching " + ordersDir);
            }
            else if (State == State.Terminated)
            {
                if (watcher != null)
                {
                    watcher.EnableRaisingEvents = false;
                    watcher.Dispose();
                }
            }
        }

        private void OnOrderFileCreated(object sender, FileSystemEventArgs e)
        {
            pendingFiles.Enqueue(e.FullPath);
        }

        protected override void OnBarUpdate()
        {
            // Process any pending order files
            while (pendingFiles.TryDequeue(out string filePath))
            {
                try
                {
                    ProcessOrderFile(filePath);
                }
                catch (Exception ex)
                {
                    Print("AlphaAgentsBridge ERROR: " + ex.Message);
                }
            }

            // Write position snapshot every 30 seconds
            if ((DateTime.Now - lastPositionWrite).TotalSeconds >= 30)
            {
                WritePositionSnapshot();
                lastPositionWrite = DateTime.Now;
            }

            // Write bar data every bar
            WriteBarData();
        }

        private void ProcessOrderFile(string filePath)
        {
            if (!File.Exists(filePath)) return;

            // Small delay to ensure file is fully written
            System.Threading.Thread.Sleep(50);

            string json = File.ReadAllText(filePath);
            var order = JsonConvert.DeserializeObject<BridgeOrder>(json);

            if (order == null) return;

            // Check if this order is for our instrument
            string ourInstrument = Instrument.FullName;
            if (!string.IsNullOrEmpty(order.instrument) &&
                order.instrument != "ALL" &&
                !ourInstrument.Contains(order.instrument.Split(' ')[0]))
            {
                return; // Not for us
            }

            Print(string.Format("AlphaAgentsBridge: Processing {0} {1} {2} qty={3}",
                order.action, order.instrument, order.order_id, order.quantity));

            string status = "REJECTED";
            double fillPrice = 0;
            string message = "";

            try
            {
                switch (order.action.ToUpper())
                {
                    case "BUY":
                        EnterLong(order.quantity, "ALPHA_" + order.order_id);
                        activeSignals[order.order_id] = "LONG";
                        status = "SUBMITTED";
                        break;

                    case "SELL":
                        EnterShort(order.quantity, "ALPHA_" + order.order_id);
                        activeSignals[order.order_id] = "SHORT";
                        status = "SUBMITTED";
                        break;

                    case "FLATTEN":
                        if (Position.MarketPosition == MarketPosition.Long)
                        {
                            ExitLong("ALPHA_FLAT_" + order.order_id, "");
                        }
                        else if (Position.MarketPosition == MarketPosition.Short)
                        {
                            ExitShort("ALPHA_FLAT_" + order.order_id, "");
                        }
                        status = "SUBMITTED";
                        break;

                    default:
                        message = "Unknown action: " + order.action;
                        break;
                }
            }
            catch (Exception ex)
            {
                message = ex.Message;
            }

            // Write status
            WriteStatus(order.order_id, status, fillPrice, message);

            // Delete the order file
            try { File.Delete(filePath); } catch { }
        }

        protected override void OnExecutionUpdate(Execution execution, string executionId,
            double price, int quantity, MarketPosition marketPosition,
            string orderId, DateTime time)
        {
            // Update status with fill price
            foreach (var kvp in activeSignals.ToList())
            {
                if (orderId.Contains(kvp.Key))
                {
                    WriteStatus(kvp.Key, "FILLED", price, "");
                    activeSignals.Remove(kvp.Key);
                    break;
                }
            }
        }

        private void WriteStatus(string orderId, string status, double fillPrice, string message)
        {
            var statusObj = new
            {
                order_id = orderId,
                status = status,
                fill_price = fillPrice,
                fill_time = DateTime.Now.ToString("o"),
                message = message
            };

            string json = JsonConvert.SerializeObject(statusObj, Formatting.Indented);
            string path = Path.Combine(statusDir, orderId + ".json");
            File.WriteAllText(path, json);
        }

        private void WritePositionSnapshot()
        {
            var snapshot = new
            {
                instrument = Instrument.FullName,
                quantity = Position.Quantity * (Position.MarketPosition == MarketPosition.Long ? 1 : -1),
                avg_entry = Position.AveragePrice,
                unrealized_pnl = Position.GetUnrealizedProfitLoss(PerformanceUnit.Currency, Close[0]),
                realized_pnl = SystemPerformance.AllTrades.TradesPerformance.Currency.CumProfit,
                account = Account.Name,
                market_position = Position.MarketPosition.ToString(),
                timestamp = DateTime.Now.ToString("o")
            };

            string json = JsonConvert.SerializeObject(snapshot, Formatting.Indented);
            string path = Path.Combine(positionsDir, "position_" + Instrument.MasterInstrument.Name + ".json");
            File.WriteAllText(path, json);
        }

        private void WriteBarData()
        {
            // Write current bar data for the Python engine
            if (CurrentBar < 1) return;

            try
            {
                var bars = new List<object>();
                int lookback = Math.Min(CurrentBar, 500);
                for (int i = lookback - 1; i >= 0; i--)
                {
                    bars.Add(new
                    {
                        Date = Time[i].ToString("yyyy-MM-dd HH:mm:ss"),
                        Open = Open[i],
                        High = High[i],
                        Low = Low[i],
                        Close = Close[i],
                        Volume = (double)Volume[i]
                    });
                }

                string json = JsonConvert.SerializeObject(bars);
                string path = Path.Combine(barsDir, Instrument.MasterInstrument.Name + ".json");
                File.WriteAllText(path, json);
            }
            catch { }
        }
    }

    // JSON order model
    public class BridgeOrder
    {
        public string order_id { get; set; }
        public string action { get; set; }
        public string instrument { get; set; }
        public int quantity { get; set; }
        public string order_type { get; set; }
        public double price { get; set; }
        public string strategy { get; set; }
        public string account { get; set; }
        public string timestamp { get; set; }
    }
}
