# Mapeamento de Classes: CYDGUI -> micropython-ugraphics

| Classe Atual | Novo Modulo | Justificativa |
|---|---|---|
| cydgui.graphics.animation.Animation | graphics.animation.animation.Animation | Mesma responsabilidade de definicao de sequencia e modo. |
| cydgui.graphics.animation_mode.AnimationMode | graphics.animation.animation.AnimationMode | Enum leve para modos de playback em MicroPython. |
| cydgui.graphics.animator.Animator | graphics.animation.animation_player.AnimationPlayer | Mesmo controle temporal, nome alinhado com API da nova engine. |
| cydgui.graphics.frame.Frame | graphics.animation.frame.Frame | Metadado por frame continua na camada de animacao. |
| cydgui.graphics.sprite.Sprite | graphics.sprites.sprite.Sprite | Entidade principal de sprite da engine. |
| cydgui.graphics.sprite_frame.SpriteFrame | graphics.sprites.spritesheet.SpriteFrame | Mantido junto de spritesheet para reduzir acoplamento entre modulos. |
| cydgui.graphics.spritesheet.SpriteSheet | graphics.sprites.spritesheet.SpriteSheet | Reuso direto de leitura RGB565/caching/flip. |
| cydgui.graphics.sprite_atlas.SpriteAtlas | graphics.sprites.spriteatlas.SpriteAtlas | Registro simples de animacoes por nome. |
| (equivalente sem classe unica) | graphics.sprites.animated_sprite.AnimatedSprite | Alias leve de Sprite para API explicita de sprite animado. |

## Componentes novos (esqueletos)
- backgrounds/*: base para fundos desacoplados de driver.
- tilemap/*: base para mapas de tiles sem dependencia de hardware.
- camera/camera.py: deslocamento de viewport no mundo virtual.
- scene/*: organizacao de layers/scene manager.
- widgets/*: estrutura minima opcional, separada do nucleo de sprite/animacao.
- assets/*: utilitarios de recursos RGB565/bitmap.
