from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Question, Comment, Category
from django.contrib.auth.forms import UserCreationForm


# LIST ALL QUESTIONS (approved only)
def question_list(request):
    questions = Question.objects.filter(approved=True).order_by('-created_at')
    return render(request, 'forum/question_list.html', {'questions': questions})

# VIEW SINGLE QUESTION AND COMMENTS
def question_detail(request, question_id):
    question = get_object_or_404(Question, id=question_id, approved=True)
    comments = Comment.objects.filter(question=question)

    if request.method == 'POST':
        text = request.POST['text']
        Comment.objects.create(question=question, user=request.user, text=text)
        return redirect('question_detail', question_id=question.id)

    return render(request, 'forum/question_detail.html', {
        'question': question,
        'comments': comments
    })

# CREATE NEW QUESTION (pending approval)
@login_required
def create_question(request):
    categories = Category.objects.all()

    if request.method == 'POST':
        title = request.POST['title']
        content = request.POST['content']
        category_id = request.POST.get('category')
        image = request.FILES.get('image')  # for Pillow image

        Question.objects.create(
            author=request.user,
            title=title,
            content=content,
            category_id=category_id,
            image=image
        )
        return redirect('question_list')

    return render(request, 'forum/create_question.html', {'categories': categories})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'forum/register.html', {'form': form})