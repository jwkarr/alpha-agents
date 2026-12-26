# Question Frameworks for Vision Extraction

Reference this file for ready-to-use question patterns.

---

## Domain Lock Questions (Use First)

### What Category?
```
What type of thing are you building?
○ App / Tool
○ Workflow / Process
○ Content / Documentation
○ System / Infrastructure
```

### Who's It For?
```
Who will use this?
○ Just me
○ My team (2-10 people)
○ Organization (10-100)
○ Public / Anyone
```

### What's the Trigger?
```
Why are you building this now?
○ Problem I keep hitting
○ Opportunity I see
○ Someone asked for it
○ Just exploring
```

### What Exists Today?
```
What do you use currently?
○ Nothing - this is new
○ Manual process / spreadsheet
○ Existing tool that doesn't fit
○ Cobbled-together solution
```

---

## Architecture Questions

### Runtime Model
```
Where does this run?
○ User's local machine
○ Your server / cloud
○ Browser only
○ Hybrid
```

### Data Model
```
Where does the data live?
○ Local files
○ Database you control
○ Third-party service
○ User brings their own
```

### Integration Model
```
What does this connect to?
○ Standalone - no integrations
○ 1-2 specific services
○ Many integrations needed
○ Plugin/extension architecture
```

---

## Constraint Mining (Binary Rapid-Fire)

### Technical Constraints
```
Must it work offline?                    Y/N
Does it need real-time updates?          Y/N
Is mobile support required?              Y/N
Must it handle concurrent users?         Y/N
Are there performance requirements?      Y/N
```

### Business Constraints
```
Does it touch money/payments?            Y/N
Does it need user authentication?        Y/N
Will others see the output?              Y/N
Is there compliance/legal involved?      Y/N
Is there a hard deadline?                Y/N
```

### User Constraints
```
Will non-technical people use this?      Y/N
Do users need training?                  Y/N
Is self-service required?                Y/N
Do users have existing workflows?        Y/N
```

---

## Edge Case Probes (Socratic)

### Failure Scenarios
- "What happens when [X] fails?"
- "What if the data is corrupted?"
- "What if the user does something unexpected?"

### Scale Scenarios
- "What if volume is 10x what you expect?"
- "What if you have 100 users instead of 10?"
- "What happens at 2am on a Saturday?"

### Stakeholder Probes
- "Who complains if this breaks?"
- "Who needs to approve changes?"
- "Who pays for this?"

### Time Probes
- "What needs to work by next week vs next quarter?"
- "What can be manual for now?"
- "What's the MVP vs the full vision?"

---

## "Closest Match" Patterns

### For Apps/Tools
```
Which is closest to what you're building?
○ Notion (flexible workspace)
○ Slack (communication hub)
○ Airtable (structured data)
○ Linear (focused workflow)
```

### For Workflows
```
Which pattern fits best?
○ Pipeline (A → B → C)
○ Hub and spoke (central coordinator)
○ Event-driven (triggers and responses)
○ Manual with automation assists
```

### For Content
```
What format are you creating?
○ Documentation (reference)
○ Tutorial (learning path)
○ Report (analysis/findings)
○ Marketing (persuasion)
```

---

## Convergence Check Questions

### Validation
- "If I built exactly what I just described, what would be wrong?"
- "What's the first thing you'd try when you got this?"
- "What question am I not asking that I should be?"

### Priority
- "If you could only have one feature, which?"
- "What would make this a success vs a failure?"
- "What's the riskiest assumption here?"

### Scope
- "What's explicitly NOT in scope?"
- "What are you tempted to add but shouldn't?"
- "What's v2 vs v1?"

---

## Output Templates

### One-Sentence Summary Template
```
[Project Name] is a [type] that helps [who] to [do what] by [how],
so they can [outcome].
```

### Component Table Template
```
| Component | Description | Priority | Status |
|-----------|-------------|----------|--------|
| [Name] | [What it does] | P0/P1/P2 | Todo/WIP/Done |
```

### Architecture Diagram Template
```mermaid
flowchart TB
    subgraph Inputs
        input1[Input 1]
        input2[Input 2]
    end
    subgraph Core[Core System]
        proc1[Process 1]
        proc2[Process 2]
    end
    subgraph Outputs
        out1[Output 1]
    end
    input1 --> proc1
    input2 --> proc1
    proc1 --> proc2
    proc2 --> out1
```

### Constraints List Template
```
## Must Have (P0)
- [ ] Constraint 1
- [ ] Constraint 2

## Should Have (P1)
- [ ] Constraint 3

## Nice to Have (P2)
- [ ] Constraint 4

## Explicitly Not In Scope
- Constraint 5
- Constraint 6
```
