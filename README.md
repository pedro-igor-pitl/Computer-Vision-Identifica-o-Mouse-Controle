# 🖥️ Computer Vision - Identificação de Mouse e Controle

## 📌 Sobre o Projeto

Este projeto tem como objetivo aplicar técnicas de **Visão Computacional** para detectar e localizar objetos específicos (mouse e controle) em imagens utilizando **segmentação por cor no espaço HSV** com a biblioteca OpenCV.

A proposta é demonstrar, de forma prática, o funcionamento de um pipeline clássico de visão computacional, desde a análise de cores até a detecção de objetos.

---

## 🚀 Demonstração

O sistema:

* Identifica um **mouse** e um **controle**
* Aplica segmentação por cor
* Detecta os objetos
* Desenha retângulos ao redor deles

---

## 🧠 Conceitos Aplicados

* Conversão de espaço de cor (**BGR → HSV**)
* Análise de histograma HSV
* Segmentação por intervalo de cor
* Criação de máscaras binárias
* Detecção de contornos (`findContours`)
* Filtragem por área (remoção de ruído)
* Desenho de bounding boxes

---

## ⚙️ Como Funciona

### 1. Análise de Cor

O projeto utiliza histogramas HSV para entender a distribuição de cores dos objetos (mouse e controle).

### 2. Definição de Intervalos

São definidos intervalos HSV específicos para cada objeto:

* Mouse → tons específicos de cor
* Controle → outra faixa de cor

### 3. Segmentação

Utilizando `cv.inRange`, são criadas máscaras binárias para isolar os objetos.

### 4. Detecção de Objetos

Com `cv.findContours`, os objetos são identificados na imagem.

### 5. Localização

São desenhados retângulos ao redor dos objetos detectados.

---

## 🛠️ Tecnologias Utilizadas

* Python
* OpenCV
* NumPy
* Matplotlib

---

## 📂 Estrutura do Projeto

```
📁 projeto
 ┣ 📄 index.py
 ┣ 📄 imagem_mouse.png
 ┣ 📄 imagem_controle.png
 ┣ 📄 imagem_mouse_controle.jpeg
 ┗ 📄 README.md
```

---

## ▶️ Como Executar

1. Clone o repositório:

```bash
git clone https://github.com/pedro-igor-pitl/Computer-Vision-Identifica-o-Mouse-Controle.git
```

2. Instale as dependências:

```bash
pip install opencv-python numpy matplotlib
```

3. Execute o projeto:

```bash
python index.py
```

---

## 🎯 Resultado Esperado

* O mouse será detectado com um retângulo **azul**
* O controle será detectado com um retângulo **verde**
* As máscaras intermediárias serão exibidas para análise

---

## 💡 Melhorias Futuras

* Ajuste dinâmico de thresholds HSV (trackbars)
* Aplicação de operações morfológicas para reduzir ruído
* Detecção em tempo real com webcam
* Classificação com Machine Learning
* Uso de modelos de Deep Learning (YOLO, CNNs)

---

## 📚 Aprendizados

Durante o desenvolvimento deste projeto, foram consolidados conhecimentos em:

* Manipulação de imagens
* Segmentação por cor
* Detecção de objetos
* Pipeline de visão computacional

---

## 👨‍💻 Autor

Pedro Igor Torres Luz

---

## ⭐ Considerações Finais

Este projeto representa uma aplicação prática de conceitos fundamentais de visão computacional, sendo uma base sólida para evolução para técnicas mais avançadas como detecção com Deep Learning.
