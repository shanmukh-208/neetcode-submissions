class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(len(board)):
            hor_set=set()
            hor_list=[]
            for j in range(len(board)):
                if board[i][j]==".":
                    continue
                hor_list.append(board[i][j])
                hor_set.add(board[i][j])
                if len(hor_list)!=len(hor_set):
                    return False
        
        for i in range(len(board)):
            ver_set=set()
            ver_list=[]
            for j in range(9):
                if board[j][i]==".":
                    continue
                ver_list.append(board[j][i])
                ver_set.add(board[j][i])
            print(ver_list)
            print(ver_set)
            if len(ver_list)!=len(ver_set):
                return False
        
        for box_row in range(0, 9, 3):
            for box_col in range(0, 9, 3):
                box_set = set()
                for r in range(box_row, box_row + 3):
                    for c in range(box_col, box_col + 3):
                        val = board[r][c]
                        if val == ".":
                            continue
                        if val in box_set:
                            return False
                        box_set.add(val)
        return True