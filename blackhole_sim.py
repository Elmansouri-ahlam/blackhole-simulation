import pygame
import math

class Ray:
    def __init__(self, r, phi, dr, dphi):
        self.r = r
        self.phi = phi
        self.dr = dr
        self.dphi = dphi
        self.trail = []

    def update(self, bh_x, bh_y):
        r_s = 40  # black hole strength

        # avoid crash
        if self.r < 5:
            return False

       
      
        self.dr += (self.dphi ** 2) * self.r - (r_s / (self.r ** 2))

        # angular change (bending)
        self.dphi += -2.0 * self.dr * self.dphi / self.r

        # limit instability
        self.dphi = max(min(self.dphi, 0.1), -0.1)

        # damping for stability
        self.dr *= 0.999
        self.dphi *= 0.999

        # update position
        self.r += self.dr
        self.phi += self.dphi

        # convert to screen
        self.x = bh_x + self.r * math.cos(self.phi)
        self.y = bh_y + self.r * math.sin(self.phi)

        # save trail
        self.trail.append((self.x, self.y))
        if len(self.trail) > 120:
            self.trail.pop(0)

        # fall into black hole
        if self.r < 10:
            return False

        # escape far away
        if self.r > 700:
            return False

        return True


# ===================== PYGAME =====================
pygame.init()

width, height = 900, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Black Hole Ray Bending 😏")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (100, 150, 255)

bh_x, bh_y = width // 2, height // 2

# ===================== CREATE RAYS =====================
rays = []

for i in range(1200):
    impact = -250 + i * 12  # different paths

    rays.append(
        Ray(
            500,                     # far from black hole
            math.pi,                # coming from left
            -1.5,                  # moving inward
            0.002 + impact * 0.00002   # different bending
        )
    )

# ===================== LOOP =====================
running = True
clock = pygame.time.Clock()

while running:
    screen.fill((5, 5, 15))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for ray in rays[:]:
        alive = ray.update(bh_x, bh_y)

        if not alive:
            rays.remove(ray)
            continue

        # draw trail
        for pos in ray.trail:
            pygame.draw.circle(screen, BLUE, (int(pos[0]), int(pos[1])), 1)

        # draw ray head
        pygame.draw.circle(screen, WHITE, (int(ray.x), int(ray.y)), 2)

    # black hole
    pygame.draw.circle(screen, BLACK, (bh_x, bh_y), 25)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()