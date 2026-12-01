# lec0930 - BST insert 구현
class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    # 0. 생성자
    def __init__(self):
        self.node = None
    
    # 1. 탐색 메서드
    def search(self, key, node = False):
        # 1.1. 기본 루트노드 지정 조건문
        if node is False:
            node = self.node
        
        # 1.2. key 일치 여부 확인 조건문    
        if (not node) or (node.key == key):
           return node
        
        # 1.3. 자식노드 이동 조건문      
        if key < node.key:
           return self.search(key, node.left)
        elif key > node.key:    
           return self.search(key, node.right)
       
        print("탐색실패")
      
    # 2. 삽입 메서드
    def insert(self, key):
       
        new_node = TreeNode(key)
        
        if(self.node is None):
            self.node = new_node
            return
        else:
            p = None             # p는 이전탐색노드(부모노드)
            tmp = self.node      # 루트노드를 받아 탐색을 진행하려는 임시노드
            
            while(tmp is not None):
                p = tmp
                if(key < tmp.key):      # 1) 삽입값 < 현재 노드 key
                    tmp = tmp.left
                elif(key > tmp.key):    # 2) 삽입값 > 현재 노드 key
                    tmp = tmp.right
                elif(key == tmp.key):   # 3) 삽입값 = 현재 노드 key (중복)
                    return
                
            # p는 삽입될 자리의 부모 노드 -> 왼쪽에 넣을지, 오른쪽에 넣을지 결정.               
            if(key < p.key):   
                p.left = new_node
            elif(key > p.key):
                p.right = new_node
                
            return    
            
