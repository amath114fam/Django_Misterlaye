from django.shortcuts import render
from .models import Article, Categorie, Commentaire
from django.views.generic import CreateView,DetailView, ListView ,UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.urls import reverse_lazy
from .forms import CommentForm, InscriptionForm
from django.shortcuts import redirect
from django.contrib.auth.views import LoginView

# Create your views here.
class ArticleView(ListView):
    model = Article
    template_name="liste_article.html"
    context_object_name = 'articles'
    

class CategorieView(ListView):
    model = Categorie
    template_name = "liste_categorie.html"
    context_object_name = 'categories'

class DetailArticleView(DetailView):
    model = Article
    template_name="detail_article.html"
    context_object_name = 'article'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["comments"] = Commentaire.objects.filter(article=self.object).order_by('-date_commentaire')
        context["form"] = CommentForm()
        return context
    def post(self, request, *args, **kwargs):
        self.object = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            commentaire = form.save(commit=False)
            commentaire.username = request.user
            commentaire.article = self.object 
            commentaire.save()
            return redirect("detail_article", pk=self.object.pk)
        
        context = self.get_context_data()
        context["form"] = form
        return self.render_to_response(context)

class InscriptionView(CreateView):
    form_class = InscriptionForm
    template_name = "inscription.html"
    success_url = reverse_lazy('connexion') 

class updateComment(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Commentaire
    template_name = "updateComment.html"
    fields = ["message"]
    def test_func(self):
        comment = self.get_object()
        return self.request.user == comment.username

    def get_success_url(self):
        return reverse_lazy('detail_article', kwargs={'pk': self.object.article.pk})

class deleteComment(LoginRequiredMixin, DeleteView):
    model = Commentaire
    template_name = "deleteComment.html"

    def get_success_url(self):
        return reverse_lazy('detail_article', kwargs={'pk': self.object.article.pk})