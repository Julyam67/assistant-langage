import streamlit as st

# --- Données : Questions et repères ---
questions = {
    3: {
        "Compréhension": [
            "Comprend-il une consigne simple ?",
            "Comprend-il une question simple (ex: 'Où est ton doudou ?') ?"
        ],
        "Expression": [
            "Fait-il des phrases de 3–4 mots ?",
            "Utilise-t-il environ 200–500 mots ?"
        ]
    },
    4: {
        "Compréhension": [
            "Comprend-il une histoire courte lue à voix haute ?",
            "Suit-il une consigne en 2 étapes (ex: prends la poupée et mets-la sur la table) ?"
        ],
        "Expression": [
            "Utilise-t-il des phrases complexes avec 'et' ou 'mais' ?",
            "Possède-t-il environ 1000 mots de vocabulaire ?"
        ]
    },
    5: {
        "Compréhension": [
            "Comprend-il une consigne complexe à 3 éléments ?",
            "Répond-il correctement à des questions 'Pourquoi ?'"
        ],
        "Expression": [
            "Peut-il raconter un événement vécu (ex: sortie au parc) ?",
            "Utilise-t-il correctement les temps verbaux (passé, futur) ?"
        ]
    },
    6: {
        "Compréhension": [
            "Comprend-il des histoires avec inférences simples ?",
            "Peut-il suivre une explication complexe (3 éléments ou plus) ?"
        ],
        "Expression": [
            "Utilise-t-il une syntaxe proche de l’adulte ?",
            "Possède-t-il environ 2500–3000 mots ?"
        ]
    }
}

repères = {
    3: "À 3 ans, l’enfant comprend des consignes simples et fait des phrases de 3–4 mots.",
    4: "À 4 ans, il comprend des histoires courtes et utilise environ 1000 mots.",
    5: "À 5 ans, il suit des consignes complexes et raconte des événements.",
    6: "À 6 ans, il comprend des inférences simples et s’exprime avec une syntaxe proche de l’adulte."
}

options = {"Jamais": 0, "Parfois": 1, "Souvent": 2}

# --- Interface Streamlit ---
st.title("👶 Assistant Langage (3–6 ans)")
st.write("Un petit questionnaire pour aider les parents à observer les capacités de compréhension et d’expression de leur enfant.")

# Choix de l'âge
age = st.radio("Quel est l’âge de votre enfant ?", [3, 4, 5, 6])

if age:
    st.subheader("🟦 Compréhension")
    réponses_compréhension = []
    for q in questions[age]["Compréhension"]:
        réponses_compréhension.append(st.radio(q, options.keys(), key=q))

    st.subheader("🟨 Expression")
    réponses_expression = []
    for q in questions[age]["Expression"]:
        réponses_expression.append(st.radio(q, options.keys(), key=q))

    # Bouton de validation
    if st.button("Voir les résultats"):
        score_compréhension = sum(options[r] for r in réponses_compréhension)
        score_expression = sum(options[r] for r in réponses_expression)

        st.success(f"✅ Résultats pour un enfant de {age} ans")
        st.write(f"**Score Compréhension :** {score_compréhension} / {len(réponses_compréhension)*2}")
        st.write(f"**Score Expression :** {score_expression} / {len(réponses_expression)*2}")

        st.info(f"📌 Repères développementaux : {repères[age]}")

        # Feedback simple
        if score_compréhension < len(réponses_compréhension):
            st.warning("👉 La compréhension pourrait être renforcée (lectures partagées, jeux de consignes).")
        if score_expression < len(réponses_expression):
            st.warning("👉 L’expression pourrait être enrichie (discussions, histoires, chants).")

        st.write("🌟 Merci d’avoir utilisé l’assistant langage !")
