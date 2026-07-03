# Diagnostico de Migracao para micropython-ugraphics

## Escopo analisado
Leitura integral de:
- cydgui/graphics/animation_mode.py
- cydgui/graphics/animation.py
- cydgui/graphics/animator.py
- cydgui/graphics/frame.py
- cydgui/graphics/sprite.py
- cydgui/graphics/sprite_frame.py
- cydgui/graphics/sprite_atlas.py
- cydgui/graphics/spritesheet.py

Leitura complementar para dependencias e fluxo de renderizacao:
- cydgui/widgets/sprite_widget.py
- cydgui/behaviors/cat.py
- example/cat_app/app_views/cat.py
- example/graphics/main.py

## 1. Classes atuais e responsabilidades
- AnimationMode: modos de reproducao de animacao por inteiro leve.
- Animation: descricao de sequencia de frames, fps e modo.
- Animator: controle temporal dos frames com ticks_ms/ticks_diff.
- Frame: metadados opcionais por frame (duration/anchor/data).
- SpriteFrame: frame carregado com buffer RGB565 + dimensoes.
- SpriteSheet: carregamento por arquivo RGB565, cache e flip.
- SpriteAtlas: registro de animacoes por nome.
- Sprite: estado visual, movimento, flip e integracao atlas+sheet.

## 2. Interfaces publicas relevantes
- Animation.range(...), Animation.row(...)
- Animator.play/restart/stop/update/frame
- Sprite.play/stop/restart/update/set_flip/set_velocity
- SpriteSheet.get_frame/row/close
- SpriteAtlas.add/animation/remove/names

## 3. Dependencias detectadas
- graphics -> hardware: nao detectada.
- graphics -> touch: nao detectada.
- graphics -> widgets: nao detectada.
- widgets/render -> graphics: detectada e esperada.
- exemplos com driver concreto para desenhar sprite: detectado em historico, mas engine em si nao depende de driver.

## 4. Violacoes SRP e acoplamentos
- Sprite acumula atualizacao de posicao e resolucao de frame no mesmo metodo interno. Mantido por compatibilidade e custo baixo.
- No historico do ecossistema, renderizacao de sprite podia ocorrer via driver direto fora da engine. No novo repositorio, a engine assume apenas interface Display.

## 5. Componentes reutilizaveis vs especificos
Reutilizaveis diretos:
- AnimationMode, Animation, Animator, Frame, SpriteFrame, SpriteSheet, SpriteAtlas, Sprite.

Especificos do CYDGUI (fora da engine):
- SpriteWidget (UI/widget layer)
- cat_behavior (logica de aplicacao)
- Constantes de display da aplicacao

## 6. Dependencias de display
A engine depende apenas de operacoes abstratas de display no momento de draw:
- draw_bitmap(...)
- clear(...)

Nao ha import de ILI9341/ST7789/GC9A01/XPT2046/SPI/GPIO.
