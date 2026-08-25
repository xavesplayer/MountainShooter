from game_code.Const import WIN_WIDTH
from game_code.Enemy import Enemy
from game_code.EnemyShot import EnemyShot
from game_code.Entity import Entity
from game_code.PlayerShot import PlayerShot


class EntityMediator:
    
    @staticmethod
    def __verify_collision_window(ent: Entity): # __ Make the method be private to the class
        if isinstance(ent, Enemy):
            if ent.rect.right < 0:
                ent.health = 0
        if isinstance(ent, PlayerShot):
            if ent.rect.left >= WIN_WIDTH:
                ent.health = 0
        if isinstance(ent, EnemyShot):
            if ent.rect.right <= 0:
                ent.health = 0
        pass


    @staticmethod
    def verify_collision(entity_list: list[Entity]):
        for i in range(len(entity_list)):
            entity1 = entity_list[i]
            EntityMediator.__verify_collision_window(entity1)
        for j in range(len(entity_list)):
            entity2 = entity_list[j]


    @staticmethod
    def verify_health(entity_list: list[Entity]):
        for ent in entity_list:
            if ent.health <= 0:
                entity_list.remove(ent)