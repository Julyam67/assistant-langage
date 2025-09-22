import streamlit as st

st.title("Assistant parents 3-6 ans")
st.write("Cet outil aide à réfléchir aux capacités d’attention, mémoire et langage de votre enfant.")

# --- Demande de l'âge ---
age = st.selectbox("Quel est l’âge de votre enfant ?", [3, 4, 5, 6])

# --- Partie Attention-Mémoire ---
st.header("Attention et mémoire")
questions_attention = [
    "Mon enfant a du mal à rester concentré sur un jeu ou une histoire.",
    "Mon enfant a du mal à retenir plusieurs consignes en même temps.",
    "Mon enfant change souvent d’activités sans terminer la précédente.",
    "Mon enfant oublie les consignes immédiatement après les avoir entendues. Je dois répéter plusieurs fois.",
    "Mon enfant se laisse facilement distraire par ce qu’il y a autour.",
    "Mon enfant a du mal à attendre son tour (ex : jeux, conversations).",
    "Mon enfant revient difficilement à une activité interrompue."
]

reponses_attention = []
for q in questions_attention:
    rep = st.radio(q, ["Jamais", "Parfois", "Souvent"], index=1, key=q)
    score = {"Jamais":2, "Parfois":1, "Souvent":0}[rep]
    reponses_attention.append(score)

score_attention = sum(reponses_attention)

# Seuils d’interprétation selon âge
seuils = {3:(6,14), 4:(6,14), 5:(8,14), 6:(10,14)}
borne_basse, borne_haute = seuils[age]

if score_attention >= borne_basse:
    result_attention = "Pas de souci particulier ✅"
else:
    result_attention = "Compétences attention-mémoire à travailler ⚠️"

st.subheader("Résultat attention-mémoire")
st.write(f"Score obtenu : {score_attention} (plage attendue pour {age} ans : {borne_basse}-{borne_haute})")
st.success(result_attention if '✅' in result_attention else result_attention)

# --- Partie Langage ---
st.header("Langage : compréhension et expression")

# Vocabulaire par âge
vocabulaire = {
    3: {
        "comprehension": ["canard", "ballon", "crocodile", "carré", "enveloppe", "robinet", "colère", "griffe", "épaule", "nid", "dispute", "tir à l’arc", "nager", "rose", "balcon"],
        "expression": ["chaise", "pied", "banane", "chaussure", "jaune", "pantalon", "cuillère", "tomate", "violet", "oreille", "marron", "pouce", "bouteille"]
    },
    4: {
        "comprehension": ["mesurer", "démolir", "car"],
        "expression": ["hélicoptère", "ceinture", "rhinocéros", "écureuil"]
    },
    5: {
        "comprehension": ["narine", "gland", "tordre", "cascade", "éplucher"],
        "expression": ["tabouret", "peigne"]
    },
    6: {
        "comprehension": ["pédale", "île", "hameçon", "cadenas", "félin", "uniforme"],
        "expression": ["cravate", "bureau", "poêle"]
    }
}

# Questions générales 3-4 ans
if age in [3,4]:
    st.radio("Votre enfant utilise-t-il 'je' pour parler de lui ?", ["Oui", "Non"], index=0, key="je")
    st.radio("Comprend-il des ordres doubles (ex : 'Va dans ta chambre ET prends la balle') ?", ["Oui", "Non"], index=0, key="ordre")
    st.radio("S’intéresse-t-il aux histoires simples lues dans un livre ?", ["Oui", "Non"], index=0, key="histoires")
    st.radio("Dans une phrase, comprend-il des mots spécifiques comme 'en haut', 'devant', 'avant', ou les mots de couleurs ?", ["Oui", "Non"], index=0, key="mots_specifiques")

# Vocabulaire à vérifier
st.subheader("Exemples de vocabulaire attendu")
for domaine in ["comprehension", "expression"]:
    mots = []
    # On prend tous les mots des âges <= âge actuel
    for a in range(3, age+1):
        mots += vocabulaire.get(a, {}).get(domaine, [])
    if mots:
        st.write(f"**{domaine.capitalize()} ({len(mots)} mots)** : {', '.join(mots)}")

# --- Résultats finaux ---
st.header("Recommandations")
if "⚠️" in result_attention:
    st.warning("Nous vous conseillons de : contacter un professionnel OU consulter le programme **'Se concentrer et mémoriser'**.")
else:
    st.success("Attention-mémoire : ✅ Rien à signaler.")

st.info("Pour le langage, si plusieurs mots ou consignes ne sont pas encore compris/utilisés, essayez le programme **'Apprendre et comprendre de nouveaux mots'**.")
