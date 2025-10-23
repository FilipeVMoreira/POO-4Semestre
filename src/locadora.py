from datetime import datetime, timedelta

# EXCEÇÃO PERSONALIZADA 
class LocadoraError(Exception):
    pass

class LimiteEmprestimosExcedidoError(LocadoraError):
    pass

class FilmeIndisponivelError(LocadoraError):
    pass

# Classe do Filme
class Filme:
    def __init__(self, titulo: str, genero: str, eidr: str):
        self.titulo = titulo
        self.genero = genero
        self.eidr = eidr
        self.disponivel = True
        self.data_emprestimo = None
    
    def emprestar(self):
        if not self.disponivel:
            raise FilmeIndisponivelError(f"O filme '{self.titulo}' não está disponível em nosso catálogo!")
        self.disponivel = False
        self.data_emprestimo = datetime.now()
    
    def devolver(self):
        if self.disponivel:
            raise LocadoraError(f"O filme '{self.titulo}' já está disponível no catálogo!")
        self.disponivel = True
        return self.calcular_multa()
    
    def calcular_multa(self):
        if self.data_emprestimo:
            dias_emprestimo = (datetime.now() - self.data_emprestimo).days
            if dias_emprestimo > 14:  # Prazo de 14 dias
                return (dias_emprestimo - 14) * 1.0  # R$ 1,00 por dia
        return 0.0
    
    def __str__(self):
        status = "Disponível" if self.disponivel else "Emprestado"
        return f"'{self.titulo}' - {self.genero} [{status}]"