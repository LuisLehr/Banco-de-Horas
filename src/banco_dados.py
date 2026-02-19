import oracledb

class BancoDados:
    def __init__(self):
        # --- DADOS DO BANCO ORACLE ---
        self.usuario = 'usuario'
        self.senha = 'senha'
        self.dsn = 'host_do_servidor:1521/nome_do_servico'

        # --- MODO TESTES, COLOQUE FALSE PARA CONECTAR AO BANCO REAL ---
        self.MODO_TESTE = True

        # --- Dados ficticios para o Modo Teste ---
        self._teste_nomes = {
            'LUIS HENRIQUE LEHR': 320,
            'FULANO DA SILVA': -180,
            'BELTRANO DOS SANTOS': 75,
        }

        self._teste_cracha = {
            '7580': 512,
            '1001': -439,
            '2002': 210,
        }

    def conectar(self):
        if self.MODO_TESTE: return None
        try:
            # Modo Thin do oracledb (Não precisa instalar Instant Client)
            return oracledb.connect(user=self.usuario, password=self.senha, dsn=self.dsn)
        except Exception as e:
            print(f"Erro ao conectar no Oracle: {e}")
            return None
        
    def listar_nomes_no_banco(self):
        """Retorna a lista de nomes que possuem registros na tabela BANCOHORAS"""
        if self.MODO_TESTE:
            return sorted(self._teste_nomes.keys())
        
        query = "SELECT DISTINCT NOMEFUNC FROM BANCOHORAS ORDER BY NOMEFUNC ASC"
        conn = self.conectar()
        if not conn:
            return[]
        try:
            cursor = conn.cursor()
            cursor.execute(query)
            return [linha[0] for linha in cursor.fetchall()]
        finally:
            conn.close()

    def buscar_saldo(self, valor_busca, tipo="CRACHA"):
        """ Executa o cálculo de saldo, seja por NOME ou CRACHA """

        if self.MODO_TESTE:
            if tipo == "CRACHA":
                return self._teste_cracha.get(str(valor_busca), 999)
            else:
                return self._teste_nomes.get(valor_busca.upper(), -999)
        
        coluna = "CRACHAFUNC" if tipo == "CRACHA" else "NOMEFUNC"

        query = f""" 
                    SELECT NVL(SUM(CASE WHEN CTIPOMOVIMENTO = 'A' THEN HORASMIN
                                        WHEN CTIPOMOVIMENTO = 'R' THEN -HORASMIN
                                        ELSE 0 END), 0) AS MINUTOS
                    FROM BANCOHORAS
                    WHERE {coluna} = :valor
        """

        conn = self.conectar()
        if not conn: return 0
        try: 
            cursor = conn.cursor()
            cursor.execute(query, valor=valor_busca)
            res = cursor.fetchone()
            return res[0] if res else 0
        finally:
            conn.close()
