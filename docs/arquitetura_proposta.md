# Arquitetura Proposta do Repositorio

```text
micropython-ugraphics/
|
|- src/
|  |- ugraphics/
|     |- core/
|     |  |- drawable.py
|     |  |- transform.py
|     |  |- rect.py
|     |  |- vector.py
|     |  |- color.py
|     |
|     |- sprites/
|     |  |- sprite.py
|     |  |- spritesheet.py
|     |  |- spriteatlas.py
|     |  |- animated_sprite.py
|     |
|     |- animation/
|     |  |- animation.py
|     |  |- frame.py
|     |  |- animation_player.py
|     |
|     |- backgrounds/
|     |  |- background.py
|     |  |- solid.py
|     |  |- image.py
|     |  |- tile_background.py
|     |
|     |- tilemap/
|     |  |- tile.py
|     |  |- tileset.py
|     |  |- tilelayer.py
|     |  |- tilemap.py
|     |
|     |- camera/
|     |  |- camera.py
|     |
|     |- scene/
|     |  |- scene.py
|     |  |- layer.py
|     |  |- scene_manager.py
|     |
|     |- widgets/
|     |  |- widget.py
|     |  |- container.py
|     |  |- layout.py
|     |
|     |- assets/
|     |  |- image.py
|     |  |- bitmap.py
|     |  |- rgb565.py
|     |
|     |- __init__.py
|
|- examples/
|- tests/
|- docs/
|- README.md
|- LICENSE
|- pyproject.toml
|- manifest.py
|- package.json
```

## Justificativa para pequenas variacoes
- `animation_mode.py` da implementacao original foi incorporado em `animation/animation.py` como `AnimationMode`.
- `sprite_frame.py` da implementacao original foi incorporado em `sprites/spritesheet.py` como `SpriteFrame` para reduzir numero de imports e manter baixo custo de memoria.
- Essas variacoes mantem as responsabilidades originais e nao introduzem dependencia de hardware.
