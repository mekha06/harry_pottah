from flask import Flask, render_template, request
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
model = SentenceTransformer('all-MiniLM-L6-v2')

character_profiles = {
    "Harry Potter": "brave loyal self-sacrificing impulsive moral courage",
    "Hermione Granger": "intelligent logical bookish perfectionist principled",
    "Ron Weasley": "loyal emotional humorous insecure supportive",
    "Draco Malfoy": "ambitious arrogant status-conscious competitive",
    "Snape": "strict sarcastic emotionally guarded deeply loyal",
    "Albus Dumbledore": "wise calm strategic mentor values love",
    "Luna Lovegood": "dreamy imaginative open-minded kind",
    "Neville Longbottom": "kind gentle underestimated courageous growth",
    "Dolores Umbridge": "authoritarian controlling rule-obsessed cruel",
    "Voldemort": "power-hungry manipulative ruthless control obsessed",
    "Hagrid": "kind-hearted protective loves magical creatures",
    "Bellatrix": "fanatical sadistic chaotic devoted",
    "Ginny Weasley": "confident brave independent strong",
    "Dobby": "selfless loyal freedom-loving innocent",
    "Minerva McGonagall": "strict fair principled brave",
    "Remus Lupin": "gentle wise empathetic self-sacrificing",
    "Alastor Moody": "vigilant paranoid tough protective",
    "Lavender Brown": "emotional expressive romantic"
}

alignment = {
    "Harry Potter": "Light", "Hermione Granger": "Light",
    "Ron Weasley": "Light", "Neville Longbottom": "Light",
    "Luna Lovegood": "Light", "Ginny Weasley": "Light",
    "Hagrid": "Light", "Dobby": "Light",
    "Minerva McGonagall": "Light", "Remus Lupin": "Light",

    "Snape": "Grey", "Draco Malfoy": "Grey", "Alastor Moody": "Grey",

    "Dolores Umbridge": "Dark", "Bellatrix": "Dark",
    "Voldemort": "Dark", "Lavender Brown": "Grey"
}

names = list(character_profiles.keys())
texts = list(character_profiles.values())
embeddings = model.encode(texts)

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        user_text = request.form["traits"]
        user_embedding = model.encode([user_text])
        scores = cosine_similarity(user_embedding, embeddings)[0]

        top_indices = scores.argsort()[-3:][::-1]
        top_matches = []

        dark = 0
        for i in top_indices:
            char = names[i]
            conf = round(scores[i] * 100, 2)
            align = alignment.get(char, "Grey")
            if align == "Dark":
                dark += 1
            top_matches.append((char, conf, align))

        dark_percent = int((dark / 3) * 100)
        light_percent = 100 - dark_percent

        result = {
            "matches": top_matches,
            "dark": dark_percent,
            "light": light_percent
        }

    return render_template("index.html", result=result)
app.run(debug=True)
