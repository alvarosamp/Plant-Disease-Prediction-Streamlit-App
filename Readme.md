# 🌱 Plant Disease Detection App

Um aplicativo de detecção de doenças em plantas usando Deep Learning e Streamlit, capaz de identificar doenças em folhas de milho, batata e tomate através de análise de imagens.

## 📋 Descrição

Este projeto utiliza uma rede neural convolucional (CNN) para classificar imagens de folhas de plantas e detectar doenças específicas. O modelo foi treinado para identificar três tipos de doenças:

- **Milho (Corn)**: Ferrugem Comum (Common Rust)
- **Batata (Potato)**: Requeima Precoce (Early Blight)  
- **Tomate (Tomato)**: Mancha Bacteriana (Bacterial Spot)

## 🚀 Funcionalidades

- ✅ Upload de imagens de folhas de plantas
- ✅ Pré-processamento automático das imagens
- ✅ Predição em tempo real usando modelo CNN
- ✅ Exibição da confiança da predição
- ✅ Interface web intuitiva com Streamlit
- ✅ Suporte para formatos JPG, JPEG e PNG

## 🛠️ Tecnologias Utilizadas

- **Python 3.11+**
- **Streamlit** - Interface web
- **Keras/TensorFlow** - Deep Learning
- **OpenCV** - Processamento de imagens
- **NumPy** - Computação numérica
- **Matplotlib** - Visualização de dados
- **Pandas** - Manipulação de dados

## 📁 Estrutura do Projeto

```
Plant Disease Prediction Streamlit App/
├── flask/
│   └── main_app.py          # Aplicativo Streamlit principal
├── Modelos/
│   ├── plant_disease.h5     # Modelo treinado completo
│   ├── plant_model.json     # Arquitetura do modelo
│   └── plant_model.weights.h5  # Pesos do modelo
├── codigo/
│   └── codigo.ipynb         # Notebook de treinamento
├── Collab+Code (1)/
│   └── Collab Code/
│       ├── Plant_Deseases_Prediction.ipynb
│       └── Data/            # Dataset de imagens
└── README.md
```

## 🔧 Instalação e Configuração

### Pré-requisitos

- Python 3.11 ou superior
- pip (gerenciador de pacotes Python)

### Passo a Passo

1. **Clone o repositório**
   ```bash
   git clone <url-do-repositorio>
   cd "Plant Disease Prediction Streamlit App"
   ```

2. **Crie um ambiente virtual (recomendado)**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   # ou
   source .venv/bin/activate  # Linux/Mac
   ```

3. **Instale as dependências**
   ```bash
   pip install streamlit opencv-python keras tensorflow numpy pandas matplotlib pillow scikit-learn
   ```

## 🎯 Como Usar

1. **Execute o aplicativo**
   ```bash
   cd flask
   streamlit run main_app.py
   ```

2. **Acesse no navegador**
   - O aplicativo será aberto automaticamente
   - Ou acesse: `http://localhost:8501`

3. **Faça uma predição**
   - Clique em "Browse files" para fazer upload de uma imagem
   - Selecione uma foto de folha de planta (JPG, JPEG ou PNG)
   - Clique no botão "Predict"
   - Veja o resultado da classificação e a confiança

## 🧠 Sobre o Modelo

### Arquitetura da CNN

O modelo utiliza uma arquitetura de Rede Neural Convolucional com:

- **Camadas Convolucionais**: Extração de características
- **MaxPooling**: Redução de dimensionalidade
- **Camadas Densas**: Classificação final
- **Ativação Softmax**: Saída probabilística

### Especificações Técnicas

- **Tamanho de entrada**: 256x256x3 pixels
- **Classes**: 3 (Corn-Common_rust, Potato-Early_blight, Tomato-Bacterial_spot)
- **Otimizador**: Adam (learning rate: 0.0001)
- **Função de perda**: Categorical Crossentropy
- **Métrica**: Accuracy

### Pré-processamento

- Redimensionamento para 256x256 pixels
- Normalização dos valores de pixel (0-1)
- Conversão para array NumPy 4D

## 📊 Desempenho

O modelo foi treinado com:
- **Early Stopping** para evitar overfitting
- **Divisão de dados**: 80% treino, 20% teste
- **Validação**: 20% dos dados de treino
- **Epochs**: Até 80 (com early stopping)
- **Batch size**: 128

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Melhorias Futuras

- [ ] Adicionar mais tipos de plantas e doenças
- [ ] Implementar data augmentation para melhor generalização
- [ ] Adicionar confidence threshold configurável
- [ ] Criar API REST para integração
- [ ] Implementar sistema de histórico de predições
- [ ] Adicionar suporte para batch prediction
- [ ] Melhorar a interface do usuário

## 🐛 Problemas Conhecidos

- **Dependências**: Alguns warnings do TensorFlow podem aparecer (não afetam funcionamento)
- **Performance**: Primeiro carregamento pode ser lento devido ao tamanho do modelo
- **Compatibilidade**: Testado principalmente no Windows

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 👥 Autores

- **Seu Nome** - *Desenvolvimento inicial* - [Seu GitHub](https://github.com/seuusuario)

## 🙏 Agradecimentos

- Dataset fornecido por PI Analytics
- Comunidade Streamlit
- Documentação do Keras/TensorFlow
- Contribuidores do OpenCV

---

**⚠️ Nota**: Este é um projeto educacional/demonstrativo. Para uso em produção agrícola real, recomenda-se validação adicional com especialistas em fitopatologia.

**📧 Contato**: [seu.email@exemplo.com](mailto:seu.email@exemplo.com)
