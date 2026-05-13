from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Commentaire


@receiver(post_save, sender=Commentaire)
def notification_commentaire(sender, instance, created, **kwargs):
    if created:
        titre_article = instance.article.titre
        auteur_article = instance.article.auteur
        contenu_article = instance.article.contenu

    print (f"{titre_article} - {auteur_article} - {contenu_article}")

