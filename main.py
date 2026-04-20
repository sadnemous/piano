from flask import Flask, request, render_template_string

app = Flask(__name__)

LEVELS = [
    "Preparatory",
    "Level 1",
    "Level 2",
    "Level 3",
    "Level 4",
    "Level 5",
    "Level 6",
    "Level 7",
    "Level 8",
    "Level 9",
    "Level 10",
]

EXERCISE_PROMPTS = {
    "Preparatory": "simple five-finger pattern in C major",
    "Level 1": "short melody with stepwise motion in G major",
    "Level 2": "two-bar phrase with one octave leap in D major",
    "Level 3": "rhythmic phrase with syncopation in F major",
    "Level 4": "a short sight-reading excerpt in A minor",
    "Level 5": "a phrase with chromatic motion in E minor",
    "Level 6": "an uninterrupted line with mixed articulation in B flat major",
    "Level 7": "a passage with hand coordination and dynamic contrast",
    "Level 8": "an excerpt with accidentals and moderate tempo",
    "Level 9": "a sight-reading challenge with shifting patterns",
    "Level 10": "a longer excerpt with a faster tempo and varied textures",
}

EXERCISE_NOTATIONS = {
    "Preparatory": [
        {
            "right": [{"keys": ["c/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["f/5"], "duration": "q"}],
            "left": [{"keys": ["c/4"], "duration": "q"}, {"keys": ["b/3"], "duration": "q"}, {"keys": ["a/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "q"}, {"keys": ["f/5"], "duration": "q"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}],
            "left": [{"keys": ["f/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}, {"keys": ["a/3"], "duration": "q"}, {"keys": ["b/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/5"], "duration": "q"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}],
            "left": [{"keys": ["c/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}, {"keys": ["c/4"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/5"], "duration": "h"}, {"keys": ["d/5"], "duration": "h"}],
            "left": [{"keys": ["g/3"], "duration": "h"}, {"keys": ["f/3"], "duration": "h"}]
        },
        {
            "right": [{"keys": ["e/5"], "duration": "h"}, {"keys": ["f/5"], "duration": "h"}],
            "left": [{"keys": ["e/3"], "duration": "h"}, {"keys": ["d/3"], "duration": "h"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}],
            "left": [{"keys": ["d/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["f/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/6"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}],
            "left": [{"keys": ["c/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["f/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/5"], "duration": "8"}, {"keys": ["d/5"], "duration": "8"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["f/5"], "duration": "q"}],
            "left": [{"keys": ["g/3"], "duration": "8"}, {"keys": ["a/3"], "duration": "8"}, {"keys": ["b/3"], "duration": "q"}, {"keys": ["c/4"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "8"}, {"keys": ["a/5"], "duration": "8"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}],
            "left": [{"keys": ["f/3"], "duration": "8"}, {"keys": ["e/3"], "duration": "8"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/5"], "duration": "q"}, {"keys": ["c/5"], "duration": "q"}, {"keys": ["c/5"], "duration": "q"}, {"keys": ["c/5"], "duration": "q"}],
            "left": [{"keys": ["c/4"], "duration": "q"}, {"keys": ["c/4"], "duration": "q"}, {"keys": ["c/4"], "duration": "q"}, {"keys": ["c/4"], "duration": "q"}]
        },
    ],
    "Level 1": [
        {
            "right": [{"keys": ["g/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}],
            "left": [{"keys": ["g/3"], "duration": "q"}, {"keys": ["f/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["d/6"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}],
            "left": [{"keys": ["c/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["f/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}, {"keys": ["g/6"], "duration": "q"}],
            "left": [{"keys": ["g/2"], "duration": "q"}, {"keys": ["b/2"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "h"}, {"keys": ["e/5"], "duration": "h"}],
            "left": [{"keys": ["c/3"], "duration": "h"}, {"keys": ["g/2"], "duration": "h"}]
        },
        {
            "right": [{"keys": ["f#/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}],
            "left": [{"keys": ["b/2"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/6"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}],
            "left": [{"keys": ["f/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "8"}, {"keys": ["a/5"], "duration": "8"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}],
            "left": [{"keys": ["g/3"], "duration": "8"}, {"keys": ["f/3"], "duration": "8"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["d/6"], "duration": "8"}, {"keys": ["c/6"], "duration": "8"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}],
            "left": [{"keys": ["c/3"], "duration": "8"}, {"keys": ["d/3"], "duration": "8"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["f/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}],
            "left": [{"keys": ["g/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["b/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["g/5"], "duration": "q"}, {"keys": ["f#/5"], "duration": "q"}],
            "left": [{"keys": ["d/3"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}, {"keys": ["b/2"], "duration": "q"}, {"keys": ["a/2"], "duration": "q"}]
        },
    ],
    "Level 2": [
        {
            "right": [{"keys": ["d/5"], "duration": "q"}, {"keys": ["f#/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}],
            "left": [{"keys": ["d/3"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}, {"keys": ["b/2"], "duration": "q"}, {"keys": ["a/2"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["d/6"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}],
            "left": [{"keys": ["d/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["f#/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["d/5"], "duration": "8"}, {"keys": ["f#/5"], "duration": "8"}, {"keys": ["g/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}],
            "left": [{"keys": ["d/3"], "duration": "8"}, {"keys": ["c/3"], "duration": "8"}, {"keys": ["b/2"], "duration": "q"}, {"keys": ["a/2"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["b/5"], "duration": "q"}, {"keys": ["c/6"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}, {"keys": ["f#/6"], "duration": "q"}],
            "left": [{"keys": ["a/2"], "duration": "q"}, {"keys": ["b/2"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["a/5"], "duration": "h"}, {"keys": ["d/6"], "duration": "h"}],
            "left": [{"keys": ["d/3"], "duration": "h"}, {"keys": ["a/2"], "duration": "h"}]
        },
        {
            "right": [{"keys": ["g/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}],
            "left": [{"keys": ["g/3"], "duration": "q"}, {"keys": ["a/3"], "duration": "q"}, {"keys": ["b/3"], "duration": "q"}, {"keys": ["d/4"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["f#/5"], "duration": "8"}, {"keys": ["g/5"], "duration": "8"}, {"keys": ["a/5"], "duration": "q"}, {"keys": ["b/5"], "duration": "q"}],
            "left": [{"keys": ["f#/3"], "duration": "8"}, {"keys": ["g/3"], "duration": "8"}, {"keys": ["a/3"], "duration": "q"}, {"keys": ["b/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["d/6"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}, {"keys": ["d/6"], "duration": "q"}],
            "left": [{"keys": ["d/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["f#/5"], "duration": "q"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}, {"keys": ["c/5"], "duration": "q"}],
            "left": [{"keys": ["f#/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["c/3"], "duration": "q"}]
        },
        {
            "right": [{"keys": ["c/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}, {"keys": ["f#/5"], "duration": "q"}, {"keys": ["a/5"], "duration": "q"}],
            "left": [{"keys": ["c/3"], "duration": "q"}, {"keys": ["d/3"], "duration": "q"}, {"keys": ["e/3"], "duration": "q"}, {"keys": ["f#/3"], "duration": "q"}]
        },
    ],
    "Level 3": [
        [{"keys": ["f/4"], "duration": "8"}, {"keys": ["g/4"], "duration": "8"}, {"keys": ["a/4"], "duration": "q"}, {"keys": ["bb/4"], "duration": "q"}],
        [{"keys": ["c/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["f/5"], "duration": "q"}],
        [{"keys": ["f/4"], "duration": "h"}, {"keys": ["a/4"], "duration": "h"}],
        [{"keys": ["bb/4"], "duration": "q"}, {"keys": ["g/4"], "duration": "q"}, {"keys": ["f/4"], "duration": "q"}, {"keys": ["e/4"], "duration": "q"}],
        [{"keys": ["d/4"], "duration": "8"}, {"keys": ["e/4"], "duration": "8"}, {"keys": ["f/4"], "duration": "q"}, {"keys": ["g/4"], "duration": "q"}],
        [{"keys": ["a/4"], "duration": "q"}, {"keys": ["bb/4"], "duration": "q"}, {"keys": ["c/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}],
        [{"keys": ["f/4"], "duration": "q"}, {"keys": ["f/4"], "duration": "q"}, {"keys": ["f/4"], "duration": "q"}, {"keys": ["f/4"], "duration": "q"}],
        [{"keys": ["bb/4"], "duration": "8"}, {"keys": ["a/4"], "duration": "8"}, {"keys": ["g/4"], "duration": "q"}, {"keys": ["f/4"], "duration": "q"}],
        [{"keys": ["e/4"], "duration": "q"}, {"keys": ["f/4"], "duration": "q"}, {"keys": ["g/4"], "duration": "q"}, {"keys": ["a/4"], "duration": "q"}],
        [{"keys": ["c/5"], "duration": "h"}, {"keys": ["bb/4"], "duration": "h"}],
    ],
}

TEMPLATE = """
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Piano Sight-Reading Practice</title>
  <style>
    body { font-family: Arial, sans-serif; margin: 0; padding: 0; background: #f8f9fa; color: #212529; }
    .container { max-width: 900px; margin: 3rem auto; padding: 2rem; background: #fff; border-radius: 10px; box-shadow: 0 4px 16px rgba(0,0,0,0.08); }
    h1, h2 { margin-top: 0; }
    .level-form select, .level-form button { font-size: 1rem; padding: 0.8rem 1rem; }
    .level-form button { margin-left: 0.75rem; }
    .question { padding: 1rem; border: 1px solid #e1e5ea; border-radius: 8px; margin-bottom: 1rem; background: #f1f4f8; }
    .question strong { display: block; margin-bottom: 0.5rem; }
    .footer { margin-top: 2rem; font-size: 0.95rem; color: #6c757d; }
    .score { margin: 0.75rem 0; }
  </style>
  <script src="/static/vexflow.min.js"></script>
</head>
<body>
  <div class="container">
    <h1>Piano Sight-Reading Practice</h1>
    <p>Run on <strong>localhost:9090</strong>. Choose one of the RCM levels and get a 10-question practice session.</p>

    <form class="level-form" method="get" action="/practice">
      <label for="level">Choose your level:</label>
      <select id="level" name="level" required>
        <option value="">-- Select RCM Level --</option>
        {% for level in levels %}
          <option value="{{ level }}" {% if level == selected_level %}selected{% endif %}>{{ level }}</option>
        {% endfor %}
      </select>
      <button type="submit">Start Practice</button>
    </form>

    {% if exercises %}
      <h2>Practice Session for {{ selected_level }}</h2>
      <p>Complete each question in order. There are 10 questions in this session.</p>
      {% for question in exercises %}
        <div class="question">
          <strong>Question {{ loop.index }}</strong>
          <div>{{ question.prompt }}</div>
          <div class="score" id="score-right-{{ loop.index }}"></div>
          <div class="score" id="score-left-{{ loop.index }}"></div>
        </div>
      {% endfor %}
      <script>
        document.addEventListener('DOMContentLoaded', function () {
          const exercises = {{ exercises | tojson | safe }};
          const renderStaff = (div, clef, notes) => {
            const VF = Vex.Flow;
            const renderer = new VF.Renderer(div, VF.Renderer.Backends.SVG);
            renderer.resize(520, 140);
            const context = renderer.getContext();
            const stave = new VF.Stave(10, 0, 500);
            stave.addClef(clef).addTimeSignature('4/4');
            stave.setContext(context).draw();
            const staveNotes = notes.map(data => new VF.StaveNote(data));
            const voice = new VF.Voice({ num_beats: 4, beat_value: 4 });
            voice.addTickables(staveNotes);
            new VF.Formatter().joinVoices([voice]).format([voice], 400);
            voice.draw(context, stave);
          };

          exercises.forEach((exercise, index) => {
            const idx = index + 1;
            const rightNotes = Array.isArray(exercise.notes) ? exercise.notes : exercise.notes.right;
            const leftNotes = exercise.notes.left;

            const divRight = document.getElementById(`score-right-${idx}`);
            if (divRight && rightNotes) {
              renderStaff(divRight, 'treble', rightNotes);
            }

            const divLeft = document.getElementById(`score-left-${idx}`);
            if (divLeft && leftNotes) {
              renderStaff(divLeft, 'bass', leftNotes);
            }
          });
        });
      </script>
    {% endif %}

    <div class="footer">
      <p>Each session is generated from the selected RCM level. Use the prompts to guide your sight-reading.</p>
    </div>
  </div>
</body>
</html>
"""


def generate_exercises(level: str) -> list[dict[str, object]]:
    prompt = EXERCISE_PROMPTS.get(level, "a short sight-reading excerpt")
    notations = EXERCISE_NOTATIONS.get(level, [])
    return [
        {
            "prompt": f"Sight-reading exercise {i + 1}: {prompt}. Focus on steady tempo, even rhythm, and clean fingering.",
            "notes": notations[i % len(notations)] if notations else {
                "right": [{"keys": ["c/5"], "duration": "q"}, {"keys": ["d/5"], "duration": "q"}, {"keys": ["e/5"], "duration": "q"}, {"keys": ["f/5"], "duration": "q"}],
                "left": [{"keys": ["c/4"], "duration": "q"}, {"keys": ["b/3"], "duration": "q"}, {"keys": ["a/3"], "duration": "q"}, {"keys": ["g/3"], "duration": "q"}]
            },
        }
        for i in range(10)
    ]


@app.route("/")
def index():
    return render_template_string(
        TEMPLATE,
        levels=LEVELS,
        selected_level=None,
        exercises=None,
    )


@app.route("/practice")
def practice():
    level = request.args.get("level", "").strip()
    if not level or level not in LEVELS:
        return render_template_string(
            TEMPLATE,
            levels=LEVELS,
            selected_level=None,
            exercises=None,
        )

    exercises = generate_exercises(level)
    return render_template_string(
        TEMPLATE,
        levels=LEVELS,
        selected_level=level,
        exercises=exercises,
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=9090, debug=True)
