import json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
D='/tmp/claude-0/s/444296132617/scratchpad/tts/'
L=[('i1','Oi, Gabriela! Esta é a apresentação da sua marca. São quatro caminhos de logo. Cada um conta uma história diferente sobre o seu trabalho.'),
('i2','Você pediu uma marca acolhedora, sofisticada e técnica. Algo moderno, que lembrasse o corpo humano, sem repetir o que todo mundo já usa.'),
('i3','E contou como imagina a clínica: preto, madeira, e o verde das plantas. Tudo partiu daí.'),
('a1','Caminho um: Abraço.'),('a2','Começa com o G, um círculo quase fechado.'),('a3','Dentro dele, entra o P. P de Pazinato, e também de paciente.'),
('a4','O G envolve e protege, do mesmo jeito que você acolhe quem chega com dor. A ideia veio do que você ouve dos seus clientes: eles voltam pela atenção que recebem.'),
('a5','No cartão, na parede ou no uniforme, ele funciona como um selo. É o mais compacto dos quatro, e continua claro mesmo bem pequeno.'),
('c1','Caminho dois: Contorno.'),('c2','São poucas linhas, como um desenho feito à mão. Primeiro, os ombros. Depois, a cintura.'),('c3','E no centro, uma linha cor de madeira.'),
('c4','É o corpo visto de costas, sem rosto e sem vértebras. Quem olha entende na hora: aqui se cuida de corpo, postura e movimento.'),
('c5','É o caminho mais direto, e o mais artístico. Grande, na parede da clínica, ele vira quase um quadro.'),
('p1','Caminho três: Postura.'),('p2','De um lado, o G. Do outro, o P.'),('p3','E entre os dois, uma curva que sustenta as letras.'),
('p4','Essa curva sugere a linha do corpo em equilíbrio. É a osteopatia: ligar uma parte à outra, e olhar para o conjunto.'),
('p5','O nome em letras maiúsculas, com espaço entre elas, deixa tudo mais clássico. É o caminho mais próximo das imagens que você já tinha.'),
('b1','Caminho quatro: Broto.'),('b2','O G e o P nascem da mesma haste, e se abrem como duas folhas.'),
('b4','Ele fala de recuperação. Do corpo que volta a se mover, e a ganhar força. E conversa com o verde que você quer na clínica.'),
('b5','É o mais leve e o mais simples. Funciona em uma cor só, e por isso é fácil de bordar, gravar e recortar.'),
('f1','Resumindo. Abraço fala de acolhimento. Contorno fala do corpo. Postura fala de equilíbrio. E Broto fala de recuperação.'),
('f2','Agora é com você. Veja o PDF com calma, escolha o que mais combina, e conte o que mudaria. A partir daí, a gente refina, até ficar com a sua cara.')]
if __name__=='__main__':
    k=Kokoro(D+'kokoro-v1.0.onnx',D+'voices-v1.0.bin');d={}
    for i,t in L:
        a,r=k.create(t,voice='pf_dora',speed=.93,lang='pt-br');n=np.where(abs(a)>.01)[0];a=a[max(0,n[0]-1200):n[-1]+2400]
        sf.write(D+i+'.wav',a,r);d[i]=round(len(a)/r,2)
    json.dump(d,open(D+'dur.json','w'));print(d,sum(d.values()))
