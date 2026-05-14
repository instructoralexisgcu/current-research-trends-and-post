"""
Daily course post generator.

Generates Monday-Friday posts for five psychology/university-success courses
using the Claude API, then saves them as markdown files under posts/YYYY-MM-DD/.

Usage:
    python generate_posts.py              # generates today's posts
    python generate_posts.py 2026-05-19   # generates posts for a specific date
"""

import anthropic
import os
import sys
import pathlib
from datetime import date, datetime


# ── Course definitions ────────────────────────────────────────────────────────

COURSES = [
    {
        "slug": "introduction-to-psychology",
        "name": "Introduction to Psychology",
        "level": "introductory undergraduate",
        "focus": (
            "foundational psychology topics: the science of behavior and mental processes, "
            "major psychological perspectives (behavioral, cognitive, humanistic, biological, "
            "sociocultural), brain basics, sensation and perception, states of consciousness, "
            "memory, learning, motivation, emotion, personality overview, psychological disorders, "
            "and social psychology. Keep concepts accessible — many students have no prior "
            "psychology background."
        ),
    },
    {
        "slug": "cognitive-psychology",
        "name": "Cognitive Psychology",
        "level": "undergraduate",
        "focus": (
            "attention, perception, memory systems (sensory, working, long-term), "
            "cognitive load theory, schema theory, metacognition, problem-solving, "
            "decision-making and heuristics, language and thought, and the cognitive "
            "neuroscience of learning. Regularly connect to AI, large language models, "
            "and how technology intersects with human cognition."
        ),
    },
    {
        "slug": "personality-psychology",
        "name": "Personality Psychology",
        "level": "undergraduate",
        "focus": (
            "major personality theories (psychodynamic, humanistic, trait, social-cognitive, "
            "biological), the Big Five / OCEAN model, personality assessment, stability vs. "
            "change across the lifespan, cross-cultural personality research, personality "
            "disorders overview, and emerging research on personality and technology use."
        ),
    },
    {
        "slug": "child-adolescent-development",
        "name": "Child and Adolescent Development",
        "level": "undergraduate",
        "focus": (
            "physical, cognitive, and socioemotional development from conception through "
            "adolescence. Key theorists: Piaget, Vygotsky, Erikson, Bronfenbrenner, "
            "Bowlby/Ainsworth. Topics include prenatal development, attachment, language "
            "acquisition, moral development, identity formation, peer relationships, "
            "adolescent brain development, social media effects on youth, ACEs, and "
            "resilience."
        ),
    },
    {
        "slug": "university-success",
        "name": "University Success (Online Students)",
        "level": "all levels — adult online learners",
        "focus": (
            "practical success strategies for adult online students: self-regulated learning, "
            "time management, goal-setting, growth mindset, stress and anxiety management, "
            "imposter syndrome, financial wellness, study skills, using academic support "
            "services, AI and EdTech tools, work-life-school balance, and building community "
            "in online environments. Tone should be warm, direct, and immediately actionable."
        ),
    },
]

# ── Prompt templates ──────────────────────────────────────────────────────────

SYSTEM_PROMPT = """\
You are an experienced psychology professor creating daily discussion posts for \
online college courses. Your posts surface current research in an engaging, \
accessible way and end with a discussion question students post to in their LMS.

FORMAT — follow this structure exactly for every post:

# [Course Name] — Daily Post
**Date:** [Date]
**Theme:** [Compelling 6–10 word theme title]

---

## Why It Matters
[2–3 sentences grounding the topic in students' real lives.]

---

## The Research
[2–3 studies, articles, or media pieces. For each one use this sub-structure:]

### [Bold title of the study/article]
[3–5 sentence summary of findings and why they matter]
> **Citation:** *[Full title]* — [Journal/Source] ([Year]). [Read it here](URL)

---

## The Big Idea
[1–2 paragraphs connecting the research to a core course concept or theory. \
Name the theory explicitly.]

---

## AI & EdTech Angle
[1 paragraph — how AI, adaptive learning platforms, or digital technology \
intersects with today's topic. Be specific and current.]

---

## Discussion Question for Students
[1–2 open-ended prompts. Ask students to apply course concepts to their own \
experience. Target 150–250 word responses.]

---

*Sources for this post:*
- [Markdown bulleted list of all URLs used above]

QUALITY STANDARDS:
- Cite real, specific studies with accurate details. If you are uncertain of a URL, \
  provide the journal/source and year so students can search for it.
- Include data points and statistics where available.
- Vary topics week-to-week — do not repeat a theme used in the last 5 posts for \
  this course.
- Tone: rigorous but conversational. Write for a smart adult who is not yet an expert.
- Always weave in at least one AI or technology connection.\
"""


def get_recent_themes(posts_root: pathlib.Path, course_slug: str, n: int = 5) -> str:
    """Return the last n theme lines from a course's posts, to avoid repetition."""
    themes = []
    for day_dir in sorted(posts_root.iterdir(), reverse=True):
        if not day_dir.is_dir():
            continue
        post_file = day_dir / f"{course_slug}.md"
        if post_file.exists():
            for line in post_file.read_text(encoding="utf-8").splitlines():
                if line.startswith("**Theme:**"):
                    themes.append(line.replace("**Theme:**", "").strip())
                    break
        if len(themes) >= n:
            break
    return ", ".join(themes) if themes else "none yet"


def generate_post(
    client: anthropic.Anthropic,
    course: dict,
    target_date: date,
    posts_root: pathlib.Path,
) -> str:
    recent = get_recent_themes(posts_root, course["slug"])
    date_str = target_date.strftime("%B %d, %Y")

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        system=[
            {
                "type": "text",
                "text": SYSTEM_PROMPT,
                "cache_control": {"type": "ephemeral"},
            }
        ],
        messages=[
            {
                "role": "user",
                "content": (
                    f"Generate today's discussion post for the **{course['name']}** course.\n\n"
                    f"- Date: {date_str}\n"
                    f"- Course level: {course['level']}\n"
                    f"- Course focus areas: {course['focus']}\n"
                    f"- Recent themes to AVOID repeating: {recent}\n\n"
                    "Choose a fresh, timely topic. Prioritize research from 2024–2026. "
                    "Make the discussion question personal and thought-provoking."
                ),
            }
        ],
    )

    return response.content[0].text


def main() -> None:
    # Parse optional date argument
    if len(sys.argv) > 1:
        try:
            target_date = datetime.strptime(sys.argv[1], "%Y-%m-%d").date()
        except ValueError:
            print(f"Invalid date format: {sys.argv[1]}. Use YYYY-MM-DD.")
            sys.exit(1)
    else:
        target_date = date.today()

    # Skip weekends unless a date was explicitly passed
    if target_date.weekday() >= 5 and len(sys.argv) == 1:
        print(f"Today is {target_date.strftime('%A')} — skipping weekend generation.")
        sys.exit(0)

    date_str = target_date.strftime("%Y-%m-%d")
    posts_root = pathlib.Path("posts")
    output_dir = posts_root / date_str
    output_dir.mkdir(parents=True, exist_ok=True)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: ANTHROPIC_API_KEY environment variable is not set.")
        sys.exit(1)

    client = anthropic.Anthropic(api_key=api_key)

    print(f"Generating posts for {date_str} ({target_date.strftime('%A')})\n")

    for course in COURSES:
        print(f"  [{course['slug']}] generating...", end=" ", flush=True)
        try:
            content = generate_post(client, course, target_date, posts_root)
            filepath = output_dir / f"{course['slug']}.md"
            filepath.write_text(content, encoding="utf-8")
            print("done")
        except Exception as exc:
            print(f"ERROR: {exc}")

    print(f"\nAll posts saved to posts/{date_str}/")


if __name__ == "__main__":
    main()
