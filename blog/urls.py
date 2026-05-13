from django.urls import path
from django.contrib.auth import views as auth_views
from .views import ArticleView, CategorieView, DetailArticleView,InscriptionView, updateComment, deleteComment
urlpatterns = [
    path('', ArticleView.as_view(), name="liste_article"),
    path('categorie', CategorieView.as_view(), name="liste_categorie"),
    path('article/<int:pk>', DetailArticleView.as_view(), name="detail_article"),
    path('modifier/<int:pk>/commentaire', updateComment.as_view(), name="updateComment"),
    path('supprimer/<int:pk>/commentaire', deleteComment.as_view(), name="deleteComment"),
    path('login/', auth_views.LoginView.as_view(template_name="connexion.html"), name="login"),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('inscription/', InscriptionView.as_view(), name="register")
]
