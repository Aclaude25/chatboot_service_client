import customtkinter as ctk


##Fonction de reponses de notre chatbot
def chatbot_reponse(user_input):
    reponse =  {
        "bonjour": "Bonjour ! Comment puis-je vous aider ? 😊",
        "bonsoir": "Bonsoir ! Heureux de vous retrouver. Comment puis-je vous aider ? 🌙",
        "merci": "Avec plaisir ! N’hésitez pas si vous avez d’autres questions. 🙏",
        "au revoir": "Au revoir 👋 ! Merci pour votre visite et à très bientôt sur notre boutique.",

        # Produits
        "avez vous des chemises": "Oui, nous avons une large gamme de chemises 👕. Voulez-vous les modèles pour homme ou femme ?",
        "avez vous des robes": "Oui 👗 ! Nous proposons plusieurs styles de robes : soirée, décontractées, et professionnelles.",
        "tailles disponibles": "Nous proposons généralement les tailles du S au XXL, mais cela peut varier selon les articles.",
        "couleurs disponibles": "Cela dépend de chaque produit. Voulez-vous que je vous montre les couleurs disponibles pour un article précis ? 🎨",

        # Prix & promos
        "combien ça coûte": "Le prix varie selon le produit. Pouvez-vous préciser l’article qui vous intéresse ? 💰",
        "avez vous des promotions": "Oui 🎉 ! Nous avons actuellement des réductions allant jusqu’à -30% sur une sélection d’articles.",
        "code promo": "Vous pouvez utiliser le code BIENVENUE10 pour bénéficier de -10% sur votre première commande. 😉",

        # Livraison
        "livraison": "Nous livrons partout en Côte d'Ivoire 🇨🇮 et à l'international 🌍. Délais : 2 à 5 jours ouvrés.",
        "frais de livraison": "La livraison est gratuite à partir de 50 000 FCFA d’achats. Sinon, les frais varient entre 2 000 et 4 000 FCFA selon la zone.",
        "suivi de commande": "Vous pouvez suivre votre commande via votre espace client ou avec le numéro de suivi envoyé par email. 📦",

        # Retours & échanges
        "retour": "Oui ✅, vous pouvez retourner un article sous 14 jours s’il ne vous convient pas.",
        "échange": "Les échanges sont possibles pour la taille et la couleur, selon la disponibilité. 👌",
        "remboursement": "Un remboursement est effectué sous 7 jours après réception de l’article retourné. 💳",

        # Contact humain
        "parler à un conseiller": "Pas de souci 👩‍💻 ! Je vous mets en relation avec un conseiller humain.",
        "contact": "Vous pouvez nous contacter au 📞 +225 07 00 00 00 ou par email à support@boutique-ci.com."
    }
    return reponse.get(user_input.lower(), "Désolé je n'ai pas la reponse à votre question ...")

##Fonction pour gérer l'envoi du message
def send_message(event=None):
    user_message = user_input.get()
    if user_message.strip()!="":
        chat_history.configure(state="normal")
        chat_history.insert("end", f"Vous: {user_message}\n", "user")
        bot_repose = chatbot_reponse(user_message)
        chat_history.insert("end", f"chatboot: {bot_repose}\n", "bot")
        chat_history.configure(state="disabled")
        chat_history.see("end")
        user_input.delete(0, "end")


##Configuration de l'interface graphique
app = ctk.CTk()
app.geometry("500*600")
app.title("Chatbot Service Client")

##En-tête
header = ctk.CTkLabel(app, text= "Bienvenue sur le chatboot Service Client", font=("Arial", 18, "bold"))
header.pack(pady=10)

##Zone d'affichage des messages
chat_history = ctk.CTkTextbox(app, height=400, state="disabled")
chat_history.tag_config("user", foreground="black")
chat_history.tag_config("bot", foreground="green")
chat_history.pack(pady=10, padx=10, fill="both", expand=True)
chat_history.configure(font=("Arial", 16))


##Champ de saisie de l'utilisateur
user_input_frame = ctk.CTkFrame(app)
user_input_frame.pack(pady=10, padx=10, fill="x")

user_input = ctk.CTkEntry(user_input_frame, placeholder_text="Entrez votre massage ici ...", width=350)
user_input.pack(side="left", padx=5)

send_button = ctk.CTkButton(user_input_frame, text="Envoyer", command=send_message)
send_button.pack(side="left")

##Associer la touche "Entrée" au champ de saisie pour envoyer le message
app.bind("<Return>", send_message)

app.mainloop()
