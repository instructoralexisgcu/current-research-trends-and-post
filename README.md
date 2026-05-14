# Daily Course Posts — Psychology & University Success

Automatically generated, research-backed daily discussion posts for five courses.
Posts appear every **Monday–Friday by 7 AM ET**, committed directly to this repository.

| Course | Slug |
|--------|------|
| Introduction to Psychology | `introduction-to-psychology` |
| Cognitive Psychology | `cognitive-psychology` |
| Personality Psychology | `personality-psychology` |
| Child & Adolescent Development | `child-adolescent-development` |
| University Success (Online Students) | `university-success` |

---

## How Posts Are Organized

```
posts/
  YYYY-MM-DD/
    introduction-to-psychology.md
    cognitive-psychology.md
    personality-psychology.md
    child-adolescent-development.md
    university-success.md
```

Each post includes:
- **Theme** — the day's central idea
- **Why It Matters** — connects research to students' real lives
- **The Research** — 2–3 current studies or articles with citations and links
- **The Big Idea** — connects to a named course theory or concept
- **AI & EdTech Angle** — how technology intersects with the topic
- **Discussion Question** — ready to paste into any LMS

---

## One-Time Setup (Required)

### 1. Add your Anthropic API Key

In your GitHub repository go to:
**Settings → Secrets and variables → Actions → New repository secret**

| Name | Value |
|------|-------|
| `ANTHROPIC_API_KEY` | Your key from [console.anthropic.com](https://console.anthropic.com) |

### 2. Enable GitHub Actions

Go to **Actions** tab in your repo and click **"I understand my workflows, go ahead and enable them."**

That's it. The workflow runs automatically at 7 AM ET every weekday.

---

## Manual Controls

### Run today's posts right now
Go to **Actions → Generate Daily Course Posts → Run workflow → Run workflow**

### Generate posts for a specific date
Go to **Actions → Generate Daily Course Posts → Run workflow**,
enter a date in `YYYY-MM-DD` format, and click **Run workflow**.

### Generate locally
```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python generate_posts.py              # today
python generate_posts.py 2026-05-19   # specific date
```

---

## Recurring Themes Woven Throughout All Posts

- Cognitive offloading and AI tool use
- Stress, anxiety, and resilience as adult online learners
- Personality traits and academic performance
- Social media's effect on development and cognition
- EdTech tools and personalized learning
- Current 2024–2026 research with live citation links

---

## Customizing Topics

Edit `generate_posts.py` to adjust:
- **`COURSES`** list — add, remove, or rename courses
- **`SYSTEM_PROMPT`** — change tone, structure, or standing instructions
- **Cron schedule** — change `'0 11 * * 1-5'` in `.github/workflows/daily-posts.yml`
  (uses UTC; `0 11` = 7 AM ET in summer / 6 AM ET in winter)
