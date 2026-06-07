# Benchmark de algoritmos de ordenacao

Este projeto mede o desempenho de tres algoritmos de ordenacao:

- Bubble Sort;
- Quick Sort;
- Heap Sort.

O arquivo principal e `benchmark_sorts.py`.

## O que o benchmark mede

Para cada algoritmo e para cada tamanho de vetor, o codigo executa a ordenacao tres vezes e registra:

- tempo de execucao 1;
- tempo de execucao 2;
- tempo de execucao 3;
- tempo medio;
- desvio padrao;
- quantidade media de trocas ou movimentacoes realizadas;
- status da execucao.

Os tamanhos usados no codigo sao:

- 1.000 elementos;
- 10.000 elementos;
- 100.000 elementos.

Cada execucao tem limite de 5 minutos. Se uma ordenacao ultrapassar esse tempo, o status sera registrado como `timeout/erro`.
Quando ocorre timeout ou erro em uma execucao, o codigo nao tenta as execucoes restantes daquele mesmo algoritmo e tamanho. As execucoes restantes ficam vazias no CSV, e o benchmark continua com o proximo algoritmo.

## Como executar

```bash
python benchmark_sorts.py
```

## Arquivos gerados

Os resultados sao salvos na pasta `resultados`.

O CSV gerado e:

- `resultados/resultados_benchmark.csv`

Os graficos gerados com `matplotlib` sao:

- `resultados/linha_tempo_medio_por_tamanho.png`;
- `resultados/barras_tempo_medio_por_tamanho.png`;
- `resultados/barras_agrupadas_1000_10000_100000.png`.

## Graficos

O grafico de linha compara o crescimento do tempo medio conforme o tamanho do vetor aumenta.

O grafico de barras compara o tempo medio dos algoritmos para cada tamanho de entrada.

O grafico de barras agrupadas compara Bubble Sort, Quick Sort e Heap Sort lado a lado para 1.000, 10.000 e 100.000 elementos.
