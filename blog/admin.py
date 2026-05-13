from django.contrib import admin
from .models import Article,Commentaire, Categorie

# Register your models here.
class CategorieAdmin(admin.ModelAdmin):
    list_display = ('id', 'nom_categorie', 'description', 'date_creation')
    search_fields = ('nom_categorie',)
    ordering = ('-date_creation',)
    search_fields=('nom_categorie',)
    list_filter=('date_creation',)
admin.site.register(Categorie, CategorieAdmin)

class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'titre',
        'categorie',
        'auteur',
        'publier',
        'date_publication'
    )
    list_filter=('titre','categorie', 'date_publication',)
    search_fields=('titre',)
admin.site.register(Article, ArticleAdmin)
class CommentaireAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'username',
        'article',
        'date_commentaire',
        'message'
    )
    list_filter=('username','article', 'date_commentaire',)
    search_fields=('titre', 'message',)
admin.site.register(Commentaire, CommentaireAdmin)
