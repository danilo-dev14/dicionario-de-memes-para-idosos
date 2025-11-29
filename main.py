meme_dict = {
    'CRINGE': 'algo vergonhoso',
    'tralalero tralala': 'tubarao quadrupede com tenis azulda nike',
}

word = input('digite uma palavra para buscar o significado')
if word in meme_dict.keys():
    print('significado é...'  + meme_dict[word])

else:
    print('palavra nao adicionada')
