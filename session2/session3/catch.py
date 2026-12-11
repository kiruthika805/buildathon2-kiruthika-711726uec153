import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")
clock = pygame.time.Clock()

running = True
while running:
    # EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # DRAW
    screen.fill((20, 20, 35))
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
<!DOCTYPE html>
<html>
<head><title>Guestbook</title></head>
<body>
  <h1>📖 Buildathon Guestbook</h1>
  <p><a href="/about">About</a> · <a href="/hello/Buildathon">Say hello</a></p>

  <form action="/sign" method="post">
    <input name="name" placeholder="Your name" required>
    <textarea name="message" placeholder="Write something nice…" required></textarea>
    <button type="submit">Sign the guestbook</button>
  </form>

  <h2>Messages ({{ messages|length }})</h2>
  {% for m in messages|reverse %}
    <p><strong>{{ m.name }}</strong>: {{ m.message }}</p>
  {% else %}
    <p>No messages yet. Be the first!</p>
  {% endfor %}
</body>
</html>