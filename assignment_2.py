import assignment_1 as as1
import random
import time

# def randomized_largest_first_clique(graph : dict) -> list:
#     vertices_orig = list(graph.keys())

#     best_clique = []
#     max_clique_start = 0

#     cliques = []
#     clique = []
#     count_cliques = 0

#     # for iter in range(len(vertices_orig)):
#     for _ in range(10):

#         vertices = vertices_orig.copy()

#         while vertices:
#             vertices.sort(key=lambda x: len([v for v in graph[x] if v in vertices]), reverse=True)

#             count_iters = find_count_max_degree_vertices(vertices, graph)

#             start_number = random.randint(0, count_iters)

#             clique = []
#             best_vertex = vertices[start_number]
#             candidates_per_clique = [x for x in graph[best_vertex] if x in vertices]
#             clique.append(best_vertex)

#             while candidates_per_clique:

#                 best_vertex_per_clique = candidates_per_clique[0]
#                 clique.append(best_vertex_per_clique)
#                 candidates_per_clique = [x for x in candidates_per_clique if x in graph[best_vertex_per_clique]]

#             cliques.append(clique)
#             count_cliques += 1 
#             vertices = [item for item in vertices if item not in clique]

#         max_clique = len(max(cliques, key=len))
#         if max_clique > max_clique_start:
#             best_clique = cliques  

#     return cliques, count_cliques


# # не работает!!
# def find_count_max_degree_vertices(vertices_sorted : list, graph : dict) -> int:
#     max_degree = len(graph[vertices_sorted[0]])

#     k = 0 
#     i = 0

#     while max_degree != len(graph[vertices_sorted[i]]):
#         k += 1
#         i += 1

#     return k


# def rand_largest_first_clique_2(input_graph : dict) -> list:
#     #   нужно добавить хранение лучшей клики, потому что поиск идет долго в конце!
#     vertices = input_graph.keys()

#     current_clique = []
#     cliques = []
#     all_cliques = []


#     for i in range(4000):

#         sorted_vertices = sorted(vertices, key=lambda x: len(input_graph[x]), reverse=True).copy()

#         while sorted_vertices:

#             current_clique = []

#             current_max_degree = len(input_graph[sorted_vertices[0]])

#             count_of_verts_with_max_degree = find_count_of_vert_with_same_degree(sorted_vertices, current_max_degree)

#             start_num_vertex = random.randint(0, count_of_verts_with_max_degree - 1)

#             current_clique.append(sorted_vertices[start_num_vertex])

#             candidates = [v for v in sorted_vertices if v in input_graph[current_clique[-1]]]

#             while candidates:

#                 iteration_degree = len(input_graph[candidates[0]])

#                 iteration_count_verts = find_count_of_vert_with_same_degree(candidates, iteration_degree)

#                 iteration_choise = random.randint(0, iteration_count_verts-1)

#                 current_clique.append(candidates[iteration_choise])

#                 candidates = [v for v in candidates if v in input_graph[current_clique[-1]]]

#             cliques.append(current_clique)
#             all_cliques.append(current_clique)

#             sorted_vertices = [v for v in sorted_vertices if v not in current_clique]


#     print(len(max(all_cliques, key=len)))
#     # print("all cliques = ", all_cliques)
    
    
# def find_count_of_vert_with_same_degree(vertices : list, degree : int) -> int:
#     count_of_verts_with_max_degree = 0
#     max_degree = degree

#     for vertex in vertices:
#         if len(graph[vertex]) ==  max_degree:
#             count_of_verts_with_max_degree += 1

#     return count_of_verts_with_max_degree


def grasp(graph : dict) -> list:
    clique = []
    best_clique = []
    alpha = 0.9
    vertices = list(graph.keys())

    verticesSortedDegrees = sorted(vertices, key=lambda x: len(graph[x]))

    for _ in range(len(vertices)*50):
        clique = []
        candidates = verticesSortedDegrees.copy()
        while len(candidates) > 0:

            min_d = len(candidates)
            max_d = 0

            for item in candidates:
                current_d = len(graph[item])
                if current_d > max_d:
                    max_d = current_d
                elif current_d < min_d:
                    min_d = current_d

            lowerbound = min_d
        
            upperbound = max_d

            windowCandidates = [x for x in candidates if len(graph[x]) >= upperbound - alpha * (upperbound - lowerbound)]

            ChoisenVertex = windowCandidates[random.randint(0, len(windowCandidates)-1)] if len(windowCandidates) > 1 else windowCandidates[0]

            clique.append(ChoisenVertex)

            candidates = [x for x in candidates if x in graph[ChoisenVertex]]
        # else:
        #     if candidates:
        #         clique.append(candidates[0])

        if len(clique) > len(best_clique):
            best_clique = clique.copy()

    return best_clique

    print("best_clique = ", best_clique)  
    print("lenght of best clique = ", len(best_clique))      

    ''' phase 1 - clique constriction'''


    ''' phase 2 - local search '''





if __name__ == '__main__':

    graphs = [  'brock200_1.clq',
                'brock200_2.clq',
                'brock200_3.clq',
                'brock200_4.clq',
                'brock400_1.clq',
                'brock400_2.clq',
                'brock400_3.clq',
                'brock400_4.clq',
                'C125.9.clq',
                'gen200_p0.9_44.clq',
                'gen200_p0.9_55.clq',
                'hamming8-4.clq',
                'johnson16-2-4.clq',
                'johnson8-2-4.clq',
                'keller4.clq',
                'MANN_a27.clq',
                'MANN_a9.clq',
                'p_hat1000-1.clq',
                'p_hat1000-2.clq',
                'p_hat1500-1.clq',
                'p_hat300-3.clq',
                'p_hat500-3.clq',
                'san1000.clq',
                'sanr200_0.9.clq',
                'sanr400_0.7.clq'
                ]
    


    results = {}

    for name in graphs:

        reses = []

        start_t = time.time()

        graph, V, E = as1.read_gragh_file(name)

        clique = grasp(graph)

        end_t = time.time()

        execute_time = end_t - start_t

        length_clique = len(clique)

        reses.append(length_clique)

        reses.append(execute_time)

        results[name] = reses


    print(results)



    





