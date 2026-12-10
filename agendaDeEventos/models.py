from django.db import models

from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator, FileExtensionValidator
from .validators import validate_future_date, validate_file_size

## EmailValidator

from django.conf import settings

class Event(models.Model):
    title = models.CharField(max_length=200, validators=[MinLengthValidator(5)])
    date = models.DateField(validators=[validate_future_date])
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(500)])
    is_online = models.BooleanField(default=False)
    link = models.URLField(blank=True)
    banner = models.ImageField(upload_to="imagem/", blank=True, null=True, validators=[validate_file_size, FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])])

    ##FileField

    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="events",)

    def __str__(self):
        return self.title

class Ingresso(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='ingressos')
    nome = models.CharField(max_length=100)
    preco = models.DecimalField(max_digits=8, decimal_places=2, validators=[MinValueValidator(0)])

    def __str__(self):
        return f"{self.nome} - {self.event.title}"

# Create your models here.
class Local(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    endereço = models.CharField(max_length=200)
    capacidade = models.PositiveIntegerField()

    def __str__(self):
        return self.nome

class Categoria(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['nome']

class Evento(models.Model):
    titulo = models.CharField(max_length=200)   
    descricao = models.TextField(max_length=1000)
    inicio = models.DateTimeField()
    fim = models.DateTimeField()
    criado = models.DateTimeField(auto_now_add=True)
    Local = models.ForeignKey(Local, on_delete=models.PROTECT, related_name='eventos')
    categoria = models.ManyToManyField(Categoria, blank=True, null=True, related_name='eventos')
    banner = models.ImageField(upload_to="imagem/", blank=True, null=True, validators=[validate_file_size, FileExtensionValidator(allowed_extensions=['jpg', 'jpeg', 'png'])])

    def vagas_restantes(self):
        total_inscritos = self.inscritos.count()
        return self.Local.capacidade - total_inscritos

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['inicio']

class Atividade(models.Model):
    titulo = models.CharField(max_length=100)
    palestrante = models.CharField(max_length=100)
    horario = models.TimeField()
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='atividades')

    class Meta:
        ordering = ['horario']
    
    def __str__(self):
        return self.titulo
    
class Inscricao(models.Model):
    nome= models.CharField(max_length=100)
    email = models.EmailField()
    inscrito_em = models.DateTimeField(auto_now_add=True)
    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='inscritos')

    def __str__(self):
        return self.nome

class Relatorio(models.Model):
    presentes = models.PositiveIntegerField()
    observacoes = models.TextField(max_length=1000, null=True, blank=True)
    evento = models.OneToOneField(Evento, on_delete=models.CASCADE, related_name='relatorio')

    def __str__(self):
        return f"Relatório - {self.evento.titulo}"