# time O(n * m^2 + k), space O(n * m + k), n = len(wordList), m = len(word), k = number of paths
class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[list[str]]:
        # trans words into numbers to simplify the comparation
        BASE_CHAR_CODE = ord('a')
        def w_hash(word: str) -> int:
            h = 0
            for c in word:
                h = h * 26 + ord(c) - BASE_CHAR_CODE
            return h

        def is_adjacent(w_hash1: int, w_hash2: int) -> bool:
            if w_hash1 == w_hash2:
                return False # same word

            while not (w_hash1 == 0 and w_hash2 == 0):
                if w_hash1 % 26 != w_hash2 % 26:
                    return w_hash1 // 26 == w_hash2 // 26
                else:
                    w_hash1 //= 26
                    w_hash2 //= 26
            return False # same word

        # trans all words, O(n), O(n)
        begin_w_index = -1
        end_w_index = -1
        w_hash_list = []
        for (i, word) in enumerate(wordList):
            w_hash_list.append(w_hash(word))
            if word == beginWord:
                begin_w_index = i
            if word == endWord:
                end_w_index = i
        
        if end_w_index == -1:
            return [] # end word not in wordList
        if begin_w_index == -1:
            # add begin word into the wordList and update its index
            wordList.append(beginWord)
            w_hash_list.append(w_hash(beginWord))
            begin_w_index = len(wordList) - 1

        # print(w_hash_list)

        # build map, O(n^2), O(n^2)
        path_list = [[] for _ in range(len(w_hash_list))]
        for i in range(len(w_hash_list)):
            for j in range(i):
                if is_adjacent(w_hash_list[i], w_hash_list[j]):
                    path_list[i].append(j)
                    path_list[j].append(i)

        # print(path_list)

        # bfs search, search from end to begin so that we can get correct order while walk back
        shorteast_path_record = [[] for _ in range(len(w_hash_list))]
        searched_ws = {end_w_index}
        to_search_ws = [end_w_index]

        begin_found_flag = False
        while not begin_found_flag:
            if not to_search_ws:
                return [] # path not found

            next_to_search_ws = set()
            for i in range(len(to_search_ws)):
                for w_index in path_list[to_search_ws[i]]:
                    if w_index in searched_ws:
                        continue # already searched
                    else:
                        shorteast_path_record[w_index].append(to_search_ws[i])
                        next_to_search_ws.add(w_index)
                    if w_index == begin_w_index:
                        begin_found_flag = True
            
            searched_ws.update(next_to_search_ws)
            to_search_ws = list(next_to_search_ws)

        # print(shorteast_path_record)
        
        # dfs back to get all path from begin_word to end_word with shorteast_path_record
        result: list[list[str]] = []
        dfs_stack: list[str] = []
        def dfs(w_index: int):
            nonlocal result, dfs_stack, shorteast_path_record, wordList, end_w_index
            dfs_stack.append(wordList[w_index])
            if w_index == end_w_index:
                result.append(dfs_stack[:])
                dfs_stack.pop()
                return
            for next_index in shorteast_path_record[w_index]:
                dfs(next_index)
            dfs_stack.pop()
        dfs(begin_w_index)

        return result
