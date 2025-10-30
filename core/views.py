from django.shortcuts import render
from django.http import JsonResponse
from .rpa.coletor import executar_automacao  # Certifique-se que este módulo existe

# Página inicial
def home(request):
    return render(request, 'core/home.html')

# Página sobre
def sobre(request):
    return render(request, 'core/sobre.html')

# Página e ação RPA
def iniciar_rpa(request):
    if request.method == "POST":
        url = request.POST.get("url", "").strip()
        if not url.startswith("http"):
            url = "https://" + url
        # Chama a função de automação
        resultado = executar_automacao(url)
        return JsonResponse(resultado)
    
    # Renderiza a página RPA se for GET
    return render(request, 'core/rpa.html')


# --- Chatbot view added by assistant ---
from django.shortcuts import render
from django.core import serializers
from .models import Produto, Categoria

def chatbot(request):
    categorias = Categoria.objects.all()
    produtos = Produto.objects.all()

    categorias_json = serializers.serialize('json', categorias)
    produtos_json = serializers.serialize('json', produtos)

    return render(request, 'core/chatbot.html', {
        'categorias_json': categorias_json,
        'produtos_json': produtos_json
    })
# --- end chatbot view ---
