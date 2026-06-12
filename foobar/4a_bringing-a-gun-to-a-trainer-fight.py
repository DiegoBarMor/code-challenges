def solution(room_size, p, t, dis):
    def get_reflected_position(orig_coords, x, y):
        reflected_vector = []                # returns a vector pointing where the original vector would get reflected,
        for i,axis in enumerate(["x", "y"]): # according to x and y "shifting" reflection values and
            d0 = orig_coords[i]              # pre-established symmetrical properties of reflections
            d1 = room_size[i] - d0
            n = abs(locals()[axis])
            if locals()[axis] >= 0: reflected_vector.append(d0 + 2 * ((n // 2) * d0 + ((n + 1) // 2) * d1))
            else:                   reflected_vector.append(d0 - 2 * (((n + 1) // 2) * d0 + (n // 2) * d1))
        return reflected_vector

    def angle(u): # returns the ratio between x and y components of a vector, and the sign of its x component (returns None if x is 0)
        if u[0]: return (float(u[1]) / float(u[0]), u[0] < 0)

    def dissipates(u):  return u[0] ** 2 + u[1] ** 2 > dis ** 2 # is norm of vector higher than the dissipation constant?
    def substract(u,v): return [u[0] - v[0], u[1] - v[1]]

    beam_p_t = substract(t, p)
    if dissipates(beam_p_t): return 0

    reflections, friendly_fire = 0, 0
    known_angles = set([angle(beam_p_t)])  # stores the unique observed angles for vectors with origin p
    valid_target_found = True              # loop control boolean

    while valid_target_found:              #     2      > construction of the reflected cells, considering how many reflections they represent.
        valid_target_found = False         #   2 1 2    > analysis starts from the last left cell and moves forward in a clockwise manner
        reflections += 1                   # 2 1 0 1 2  > until reaching the starting point.
        x_dir, y_dir = 1, 1                #   2 1 2
        x_shift, y_shift = -reflections, 0 #     2

        for _ in range(reflections * 4):
            if     x_shift  == reflections: x_dir *= -1 # controls the clockwise traversal of the cells
            if abs(y_shift) == reflections: y_dir *= -1
            x_shift += x_dir;    y_shift += y_dir

            beam_p_reflt = substract(get_reflected_position(t, x_shift, y_shift), p)
            beam_p_reflp = substract(get_reflected_position(p, x_shift, y_shift), p)
            if dissipates(beam_p_reflt): continue
            valid_target_found = True

            prev_known     = len(known_angles)    # if the first time an angle is seen is a "friendly fire" instance (beam from p to reflected p),
            known_angles.add(angle(beam_p_reflp)) # then take account it must be substracted from the final result (amount of observed angles)
            if prev_known != len(known_angles): friendly_fire += 1
            known_angles.add(angle(beam_p_reflt))

    return len(known_angles) - friendly_fire

# ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
import time
def test(n, *inpt):
    start = time.time()
    output = solution(*inpt)
    print(f">>> Test {n} output: {output}, in {time.time() - start} seconds")

test(0, [3,2], [1,1], [2,1], 4)
# test(1, [3,2], [1,1], [2,1], 300)
# test(1, [3,2], [1,1], [2,1], 1000)
test(1, [300,275], [150,150], [185,100], 500)
test(2, [320,275], [150,150], [300,300], 500)
test(3, [10, 6], [9,3], [3,1], 50)
test(4, [20, 20], [2, 2], [2, 4], 5)
test(5, [2,5], [1,2], [1,4], 11)

"""
Bringing a Gun to a Trainer Fight
=================================

Uh-oh -- you've been cornered by one of Commander Lambdas elite bunny trainers! Fortunately, you grabbed a beam weapon from an abandoned storeroom while you were running through the station, so you have a chance to fight your way out. But the beam weapon is potentially dangerous to you as well as to the bunny trainers: its beams reflect off walls, meaning you'll have to be very careful where you shoot to avoid bouncing a shot toward yourself!

Luckily, the beams can only travel a certain maximum distance before becoming too weak to cause damage. You also know that if a beam hits a corner, it will bounce back in exactly the same direction. And of course, if the beam hits either you or the bunny trainer, it will stop immediately (albeit painfully).

Write a function solution(dimensions, your_position, trainer_position, distance) that gives an array of 2 integers of the width and height of the room, an array of 2 integers of your x and y coordinates in the room, an array of 2 integers of the trainer's x and y coordinates in the room, and returns an integer of the number of distinct directions that you can fire to hit the elite trainer, given the maximum distance that the beam can travel.

The room has integer dimensions [1 < x_dim <= 1250, 1 < y_dim <= 1250]. You and the elite trainer are both positioned on the integer lattice at different distinct positions (x, y) inside the room such that [0 < x < x_dim, 0 < y < y_dim]. Finally, the maximum distance that the beam can travel before becoming harmless will be given as an integer 1 < distance <= 10000.

For example, if you and the elite trainer were positioned in a room with dimensions [3, 2], your_position [1, 1], trainer_position [2, 1], and a maximum shot distance of 4, you could shoot in seven different directions to hit the elite trainer (given as vector bearings from your location): [1, 0], [1, 2], [1, -2], [3, 2], [3, -2], [-3, 2], and [-3, -2]. As specific examples, the shot at bearing [1, 0] is the straight line horizontal shot of distance 1, the shot at bearing [-3, -2] bounces off the left wall and then the bottom wall before hitting the elite trainer with a total shot distance of sqrt(13), and the shot at bearing [1, 2] bounces off just the top wall before hitting the elite trainer with a total shot distance of sqrt(5).
"""

"""
-- Python cases --
Input:
solution.solution([3,2], [1,1], [2,1], 4)
Output:
    7

Input:
solution.solution([300,275], [150,150], [185,100], 500)
Output:
    9
"""
