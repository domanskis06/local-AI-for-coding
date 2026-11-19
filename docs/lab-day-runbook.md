# Lab-day runbook (9 December)

## T-7 days
- [ ] Setup guide sent; "ready" replies tracked in a list
- [ ] Final model chosen; exercises tested with it
- [ ] Slides finished; backup PDF saved offline

## T-1 day
- [ ] USB sticks: Ollama installers (Win/macOS/Linux) + copy of models folder + this repo
- [ ] Spare laptops with the model already loaded (1–2)
- [ ] Printouts: exercise sheet + traffic-light cards (green/yellow/red)
- [ ] Dry run timed

## T-30 minutes
- [ ] Projector / HDMI adapter works; font size large in terminal
- [ ] Ollama running on the presenter machine; model **warmed up** (`ollama run <model> "hi"`)
- [ ] Demo prompts in a text file ready to paste
- [ ] Wi-Fi tested; hotspot as backup
- [ ] Roles: Giulia slides · Szymon live demos · Slava/Jan setup help · Afomia timekeeper

## Time checkpoints
| Clock | Must be at |
|---|---|
| 00:15 | theory started |
| 00:50 | Example 1 started |
| 00:58 | Example 2 started |
| 01:10 | Exercise 1 started |
| 01:18 | Exercise 2 started |
| 01:28 | final assignment started |
| 01:38 | wrap-up + collect Ollama screenshots |

## Troubleshooting
| Symptom | Quick fix |
|---|---|
| Install blocked | Pair with neighbour |
| Model not downloaded | USB copy; Windows: `%USERPROFILE%\.ollama\models`, macOS/Linux: `~/.ollama/models` |
| Very slow answers | Smaller model; close apps; check `ollama ps` |
| `connection refused` on 11434 | Start Ollama (app or `ollama serve`) |
| Nonsense answers | `/clear`, shorter prompt, restate the task |
| Python not found | `python3`, or use the pair partner's machine |
| Projector fails | Slides as PDF on a USB; demos from the presenter laptop |

## After the lab
- [ ] Collect feedback form
- [ ] Share slides + repo link with the class
- [ ] Retrospective: what to change
