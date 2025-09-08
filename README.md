# Space Shooter Game 🚀

Yo, welcome to my Space Shooter project! I'm super stoked about this one — I made all the assets myself, and the code is inspired by an awesome YouTube tutorial from Clear Code. It's a classic 2D space shooter built with Pygame, where you control a spaceship, dodge meteors, and blast them with lasers. Let’s dive into what this game’s all about!
<img width="1292" height="957" alt="image" src="https://github.com/user-attachments/assets/343db0c7-920f-4a49-b679-4322bbbd9847" />


## How It Works

This game is a simple yet fun space shooter where you:
- Control a spaceship using `WASD` keys to move around.
- Shoot lasers with the `SPACE` key to destroy incoming meteors.
- Try to survive as long as possible while racking up a score based on time survived.
- Watch out for meteors! If one hits you, it’s game over.
- Enjoy some cool explosion animations when you zap those meteors!

The game uses Pygame for rendering, sprite management, and collision detection. I created all the art assets (spaceship, stars, meteors, lasers, and explosions) myself, so it’s got a personal touch. 😎

## Features

- **Player Movement**: Smooth movement with `WASD` keys, using vector-based controls for that slick feel.
- **Laser Shooting**: Fire lasers with a cooldown (400ms) to keep things balanced.
- **Meteors**: Randomly spawning meteors with rotation and varied speeds for some chaos.
- **Collisions**: Pixel-perfect collision detection (though mask-based collision is commented out for now).
- **Explosions**: Awesome animated explosions when lasers hit meteors.
- **Score System**: Your score is based on survival time, displayed with a custom font.
- **Background**: A starry backdrop with randomly placed stars for that space vibe.

## Requirements

To run this game, you’ll need:
- Python 3.x
- Pygame (`pip install pygame`)

The game uses the following assets (included in the `images/` folder):
- `space_ship01.png`: The player’s spaceship.
- `star_01.png`: Background stars.
- `laser_01.png`: The laser projectile.
- `meteor_01.png`: The pesky meteors.
- `explosion/*.png`: 12-frame explosion animation.
- `font_01.otf`: A cool custom font for the score display.

**Note**: Sound was planned (there’s a commented-out `laser_sound.mp3`), but I couldn’t get it working on WSL. Bummer, but it still plays great!

## How to Play

1. Clone or download this repo.
2. Make sure you have Pygame installed (`pip install pygame`).
3. Place all assets in the `images/` folder (and `sounds/` if you want to add audio later).
4. Run the main script (`python main.py` or whatever you named it).
5. Use the following controls:
   - `W`: Move up
   - `A`: Move left
   - `S`: Move down
   - `D`: Move right
   - `SPACE`: Shoot lasers
   - `Esc` or close the window to quit
6. Survive as long as you can and aim for a high score!

## Code Breakdown

Here’s a quick rundown of the code:
- **Player Class**: Handles movement, laser shooting, and cooldowns. Uses `pygame.sprite.Sprite` for easy rendering.
- **Star Class**: Places static stars in the background for that cosmic aesthetic.
- **Laser Class**: Manages laser projectiles that move upward and despawn off-screen.
- **Meteor Class**: Spawns meteors with random trajectories, rotation, and a 3-second lifetime.
- **AnimatedExplosion Class**: Plays a 12-frame explosion animation when lasers hit meteors.
- **Collisions Function**: Checks for player-meteor and laser-meteor collisions (mask-based collision is optional).
- **Display Score Function**: Shows your survival time as a score with a custom font.
- **Game Loop**: Runs at a dynamic framerate, handles events, updates sprites, and draws everything.

The game loop spawns meteors every 300ms via a custom Pygame event, and the background is a solid color with stars for that spacey feel.

## Known Issues

- **Sound**: Audio is commented out because I hit issues with WSL. If you’re on a native system, uncomment the sound-related code and add a `laser_sound.mp3` to the `sounds/` folder to try it out.
- **Mask Collisions**: I experimented with mask-based collisions but commented them out for performance. You can enable them by uncommenting the `mask` lines in `Player`, `Laser`, and `Meteor` classes.
- **Transform Test**: There’s a commented-out rotation test in the `Player` class if you want to play with sprite transforms.

## Future Ideas

I’m super excited to keep tweaking this! Some ideas:
- Add sound effects (once I figure out WSL or switch to a native setup).
- Power-ups like faster shooting or shields.
- Different meteor types or enemy ships.
- A high-score system that saves your best runs.
- Maybe a boss fight? 👀

## Credits

- **Code Inspiration**: Big shoutout to Clear Code on YouTube for the awesome Pygame tutorial that guided this project.
- **Assets**: All images and animations were made by me! I’m proud of how they turned out.
- **Tools**: Built with Pygame.

## License

This is just a fun project, so feel free to mess around with it for personal use. If you want to share or modify it, just give me a shout or credit the project. 😄

---

Hope you have a blast playing this as much as I did making it! Let me know if you’ve got ideas to make it even cooler.
