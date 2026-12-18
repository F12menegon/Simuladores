import time
import matplotlib.pyplot as plt
import matplotlib.patches as patches

class SimuladorTanqueArmazenamento:
    def __init__(self, capacidade_mb: float):
        self.capacidade_total = capacidade_mb
        self.espaco_usado = 0.0
        self.arquivos = {}

        # Configuração inicial do gráfico
        plt.ion()  # Ativa o modo interativo para atualização em tempo real
        self.fig, self.ax = plt.subplots(figsize=(5, 7))

    def _atualizar_grafico(self, mensagem_status=""):
        self.ax.clear()
        
        percentual = (self.espaco_usado / self.capacidade_total) * 100
        
        # 1. Desenha a água (retângulo azul preenchido até o nível atual)
        agua = patches.Rectangle(
            (0.2, 0), 0.6, self.espaco_usado, 
            facecolor='#1E90FF', alpha=0.85, edgecolor='none'
        )
        self.ax.add_patch(agua)

        # 2. Desenha as paredes do recipiente (contorno)
        tanque = patches.Rectangle(
            (0.2, 0), 0.6, self.capacidade_total, 
            linewidth=3, edgecolor='#333333', facecolor='none'
        )
        self.ax.add_patch(tanque)

        # 3. Linha tracejada indicando o nível da superfície da água
        if self.espaco_usado > 0:
            self.ax.plot([0.2, 0.8], [self.espaco_usado, self.espaco_usado], color='#0047AB', linewidth=2)

        # Configurações dos eixos e textos
        self.ax.set_xlim(0, 1)
        self.ax.set_ylim(0, self.capacidade_total * 1.15)
        self.ax.set_xticks([])  # Remove números do eixo X
        self.ax.set_ylabel("Armazenamento (MB)", fontsize=11, fontweight='bold')
        self.ax.set_title(
            f"Ocupação: {percentual:.1f}%\n({self.espaco_usado:.1f} / {self.capacidade_total} MB)",
            fontsize=13, fontweight='bold', pad=15
        )

        # Texto informativo dentro ou acima do tanque
        self.ax.text(
            0.5, self.capacidade_total * 1.04, mensagem_status,
            ha='center', va='bottom', fontsize=9, color='#444444', style='italic'
        )

        # Remove bordas desnecessárias do gráfico
        for spine in ['top', 'right', 'bottom']:
            self.ax.spines[spine].set_visible(False)

        plt.draw()
        plt.pause(1.2)  # Pausa de 1.2s para visualizar cada etapa

    def gravar(self, nome: str, tamanho_mb: float):
        if self.espaco_usado + tamanho_mb > self.capacidade_total:
            msg = f"Falha: '{nome}' ({tamanho_mb}MB) transbordaria o limite!"
            print(msg)
            self._atualizar_grafico(msg)
            return

        # Efeito visual de enchimento gradual (animação suave)
        passos = 10
        incremento = tamanho_mb / passos
        for _ in range(passos):
            self.espaco_usado += incremento
            self._atualizar_grafico(f"Gravando: {nome}...")
            plt.pause(0.05)

        self.arquivos[nome] = tamanho_mb
        msg = f"Adicionado: {nome} (+{tamanho_mb} MB)"
        print(msg)
        self._atualizar_grafico(msg)

    def deletar(self, nome: str):
        if nome not in self.arquivos:
            return
        
        tamanho = self.arquivos.pop(nome)
        
        # Efeito visual de esvaziamento gradual
        passos = 10
        decremento = tamanho / passos
        for _ in range(passos):
            self.espaco_usado -= decremento
            self._atualizar_grafico(f"Removendo: {nome}...")
            plt.pause(0.05)

        self.espaco_usado = max(0.0, round(self.espaco_usado, 2))
        msg = f"Removido: {nome} (-{tamanho} MB)"
        print(msg)
        self._atualizar_grafico(msg)

    def manter_aberto(self):
        plt.ioff()
        plt.show()


# --- Executando a Simulação ---
if __name__ == "__main__":
    tanque = SimuladorTanqueArmazenamento(capacidade_mb=23000)
    tanque._atualizar_grafico("Recipiente vazio")

    tanque.gravar("sistema.iso", 7000)
    tanque.gravar("videos_ferias.mp4", 12000)
    tanque.gravar("jogo_grande.zip", 11000)  
    tanque.deletar("sistema.iso")          
    tanque.gravar("imagem.zip", 237)

    tanque.manter_aberto()