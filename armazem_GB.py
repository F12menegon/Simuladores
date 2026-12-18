import matplotlib.pyplot as plt
import matplotlib.patches as patches

class SimuladorArmazenamentoCelular:
    def __init__(self, capacidade_gb: float):
        self.capacidade_total = capacidade_gb
        self.itens = []  # Lista de dicionários: {'nome': str, 'tamanho': float, 'cor': str}
        
        # Paleta de cores inspirada em sistemas móveis (iOS / Android)
        self.paleta_cores = [
            '#FF595E',  # Vermelho Coral (Vídeos / Mídia)
            '#FFCA3A',  # Amarelo (Fotos)
            '#8AC926',  # Verde (Aplicativos)
            '#1982C4',  # Azul (Sistema)
            '#6A4C93',  # Roxo (Documentos)
            '#FF924C',  # Laranja (Áudio / Jogos)
            '#00BBF9',  # Ciano (Cache / Outros)
        ]
        self.indice_cor = 0

        plt.ion()
        self.fig, self.ax = plt.subplots(figsize=(7, 6))

    def _proxima_cor(self) -> str:
        cor = self.paleta_cores[self.indice_cor % len(self.paleta_cores)]
        self.indice_cor += 1
        return cor

    @property
    def espaco_usado(self) -> float:
        return sum(item['tamanho'] for item in self.itens)

    def _atualizar_grafico(self, mensagem_status="", item_animando=None):
        self.ax.clear()
        
        # Junta itens já salvos com o item que está sendo animado no momento
        lista_desenho = list(self.itens)
        if item_animando:
            lista_desenho.append(item_animando)

        base_atual = 0.0
        handles_legenda = []

        # 1. Desenha cada camada empilhada com sua cor
        for item in lista_desenho:
            if item['tamanho'] <= 0:
                continue

            retangulo = patches.Rectangle(
                (0.15, base_atual), 0.45, item['tamanho'],
                facecolor=item['cor'], edgecolor='white', linewidth=1.5
            )
            self.ax.add_patch(retangulo)

            # Escreve o nome dentro da faixa se ela for grande o suficiente

            # Prepara item para a legenda lateral
            patch_legenda = patches.Patch(
                color=item['cor'],
                label=f"{item['nome']}: {item['tamanho']:.1f} GB"
            )
            handles_legenda.append(patch_legenda)
            base_atual += item['tamanho']

        # 2. Adiciona o espaço livre na legenda
        livre = max(0.0, self.capacidade_total - base_atual)
        handles_legenda.append(
            patches.Patch(facecolor='#F0F0F0', edgecolor='#CCCCCC', label=f"Livre: {livre:.1f} GB")
        )

        # 3. Desenha o contorno externo do recipiente (cilindro/tanque)
        recipiente = patches.Rectangle(
            (0.15, 0), 0.45, self.capacidade_total,
            linewidth=2.5, edgecolor='#2B2D42', facecolor='none', zorder=10
        )
        self.ax.add_patch(recipiente)

        # Configurações visuais
        percentual = (base_atual / self.capacidade_total) * 100
        self.ax.set_xlim(0, 1.2)
        self.ax.set_ylim(0, self.capacidade_total * 1.15)
        self.ax.set_xticks([])
        self.ax.set_ylabel("Capacidade (GB)", fontsize=11, fontweight='bold')
        self.ax.set_title(
            f"Armazenamento do Dispositivo: {percentual:.1f}% usado\n"
            f"({base_atual:.1f} GB de {self.capacidade_total:.0f} GB)",
            fontsize=12, fontweight='bold', loc='left', pad=12
        )

        # Mensagem de status no topo do tanque
        self.ax.text(
            0.375, self.capacidade_total * 1.03, mensagem_status,
            ha='center', va='bottom', fontsize=9, color='#555555', style='italic'
        )

        # Legenda lateral estilo painel do celular
        self.ax.legend(
            handles=handles_legenda, loc='center left', bbox_to_anchor=(0.55, 0.5),
            frameon=False, fontsize=9.5, title="Categorias / Arquivos", title_fontsize=10
        )

        for spine in ['top', 'right', 'bottom']:
            self.ax.spines[spine].set_visible(False)

        plt.tight_layout()
        plt.draw()
        plt.pause(0.8)

    def adicionar(self, nome: str, tamanho_gb: float):
        if self.espaco_usado + tamanho_gb > self.capacidade_total:
            msg = f"Sem espaço para '{nome}' ({tamanho_gb} GB)!"
            print(msg)
            self._atualizar_grafico(msg)
            return

        cor = self._proxima_cor()
        passos = 8
        for i in range(1, passos + 1):
            tamanho_parcial = (tamanho_gb / passos) * i
            self._atualizar_grafico(
                f"Instalando/Salvando: {nome}...",
                item_animando={'nome': nome, 'tamanho': tamanho_parcial, 'cor': cor}
            )
            plt.pause(0.04)

        self.itens.append({'nome': nome, 'tamanho': tamanho_gb, 'cor': cor})
        self._atualizar_grafico(f"Salvo: {nome} (+{tamanho_gb} GB)")

    def remover(self, nome: str):
        for i, item in enumerate(self.itens):
            if item['nome'] == nome:
                removido = self.itens.pop(i)
                passos = 8
                for p in range(passos - 1, -1, -1):
                    tamanho_parcial = (removido['tamanho'] / passos) * p
                    self._atualizar_grafico(
                        f"Limpando: {nome}...",
                        item_animando={'nome': nome, 'tamanho': tamanho_parcial, 'cor': removido['cor']}
                    )
                    plt.pause(0.04)
                self._atualizar_grafico(f"Removido: {nome} (-{removido['tamanho']} GB)")
                return

    def manter_aberto(self):
        plt.ioff()
        plt.show()

    def converter_unidade(valor, de=str, para=str, binario: bool = False):
        """
        Converte valores entre B, KB, MB, GB e TB.
        binario=False -> base 1000 (padrão comercial de HDs/SSDs/celulares)
        binario=True  -> base 1024 (padrão KiB, MiB, GiB, TiB)
        """
    base = 1024 if binario else 1000
    unidades = {
        'B': 0,
        'KB': 1,
        'MB': 2,
        'GB': 3,
        'TB': 4
    }

    de = de.upper().strip()
    para = para.upper().strip()

    if de not in unidades or para not in unidades:
        raise ValueError("Unidade inválida. Use: 'B', 'KB', 'MB', 'GB' ou 'TB'.")

    # Converte primeiro para Bytes e depois para a unidade de destino
    em_bytes = valor * (base ** unidades[de])
    resultado = em_bytes / (base ** unidades[para])
    print(f"{valor} {de} = {resultado} {para}")


    def formatar_tamanho(valor_bytes: float, binario: bool = False) -> str:
        """Escolhe automaticamente a melhor unidade legível para exibir."""
        base = 1024 if binario else 1000
        for unidade in ['B', 'KB', 'MB', 'GB', 'TB']:
            if valor_bytes < base or unidade == 'TB':
                return f"{valor_bytes:.2f} {unidade}" if unidade != 'B' else f"{int(valor_bytes)} B"
            valor_bytes /= base


# --- Testando a Simulação ---
if __name__ == "__main__":
    celular = SimuladorArmazenamentoCelular(capacidade_gb=128) 
    celular._atualizar_grafico("Dispositivo iniciado")

    celular.adicionar("Sistema", 18.5)
    celular.adicionar("Apps", 34.0)
    celular.adicionar("Fotos e Vídeos", 42.0)
    celular.adicionar("Jogos", 20.0)
    celular.adicionar("Filme 4K", 25.0)  # Vai alertar falta de espaço
    celular.remover("Jogos")             # Libera espaço e as camadas acima descem
    celular.adicionar("Filme 4K", 25.0)  # Agora cabe perfeitamente

    celular.manter_aberto()
