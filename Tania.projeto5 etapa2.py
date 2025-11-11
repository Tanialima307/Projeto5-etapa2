class Filme:
    def __init__(self, titulo: str, genero: str):
        self.__titulo = titulo          
        self.__genero = genero         
        
    # Métodos getters (acesso controlado)
    def get_titulo(self):
        return self.__titulo

    def get_genero(self):
        return self.__genero

      
    def get_catalogo(self):
        return self.__catalogo

        # Método de negócio: divulgar filme
    def divulgar_filme(self):
        print(f"\n filmea empresa {self.__nome}")
       
        if not self.__catalogo:
            print("Nenhum filme disponível.")
        else:
            for fiogolme in self.__catalogo:
                print(filme.resumo())

                if __name__ == "__main__":


                    filme = Filme("Recife Assombrado 2")        
    # Criando empresas
    empresa1 = ("Tv Globo Pernambuco")
    empresa2 = ("TV Cultura")
    empresa3 = ("Blog Entrevista Vip")
    print("Divulgar filme")
