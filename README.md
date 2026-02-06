# Hogwarts Personality Spell

An interactive AI-powered web application that maps a user’s personality traits to iconic Harry Potter characters using Natural Language Processing (NLP).

---

## Project Overview

Hogwarts Personality Spell allows users to freely describe their personality in natural language.  
Instead of relying on fixed questions or keyword-based rules, the system understands the semantic meaning of the text and predicts which Harry Potter character best matches the user’s traits.

The result is presented through an animated and interactive interface along with confidence scores and moral alignment insights.

---

## Key Features

- Semantic personality analysis (not keyword-based)
- Top 3 character predictions with confidence percentages
- Moral alignment analysis: Light / Grey / Dark
- Animated and interactive user interface
- Web-based application
- Clean and modular backend design

---

## Technologies Used

### Backend
- Python
- Flask
- Sentence Transformers
- Scikit-learn

### Frontend
- HTML
- CSS

### NLP Techniques
- Sentence embeddings
- Cosine similarity for semantic matching

---

## How It Works

1. The user enters a free-form personality description.
2. The input text is converted into a sentence embedding using a pretrained transformer model.
3. Each Harry Potter character has a predefined personality profile encoded in the same embedding space.
4. Cosine similarity is used to compare the user input with character profiles.
5. The system returns the top matching characters along with confidence scores and alignment.

---

## Alignment Meaning

- Light: Empathetic, selfless, morally guided traits  
- Grey: Morally complex, conflicted, situational ethics  
- Dark: Power-driven, controlling, or authoritarian tendencies  

Alignment represents ethical tendencies inferred from personality traits and is not a judgment of good or bad.

---

## Installation and Setup

### Step 1: Clone or Download the Project
```bash
git clone <repository-url>
cd hogwarts-personality-spell
