from django.shortcuts import get_object_or_404, redirect

from blog.models import Comment, Post
from blog.utils import annotate_comments_count, paginate_queryset


class CustomListMixin:
    """Миксин для списков постов с пагинацией и подсчетом комментариев."""

    model = Post

    def get_queryset(self):
        queryset = Post.objects.select_related(
            "category", "location", "author"
        )
        return annotate_comments_count(queryset)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page_obj"] = paginate_queryset(
            self.request, self.object_list
        )
        return context


class PostChangeMixin:
    """Миксин для редактирования и удаления поста только его автором."""

    model = Post
    template_name = "blog/create.html"
    pk_url_kwarg = "post_id"

    def dispatch(self, request, *args, **kwargs):
        post = get_object_or_404(self.model, pk=self.kwargs[self.pk_url_kwarg])
        if post.author != request.user:
            return redirect("blog:post_detail", post_id=self.kwargs["post_id"])
        return super().dispatch(request, *args, **kwargs)


class CommentChangeMixin:
    """Миксин для редактирования и удаления комментария только его автором."""

    model = Comment
    template_name = "blog/comment.html"
    pk_url_kwarg = "comment_id"

    def dispatch(self, request, *args, **kwargs):
        comment = get_object_or_404(
            self.model, pk=self.kwargs[self.pk_url_kwarg]
        )
        if comment.author != request.user:
            return redirect("blog:post_detail", post_id=self.kwargs["post_id"])
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        if hasattr(form, "save"):
            form.save()
        else:
            self.object.delete()
        return redirect("blog:post_detail", post_id=self.kwargs["post_id"])
