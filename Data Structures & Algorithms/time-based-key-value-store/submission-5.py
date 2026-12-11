class TimeMap:
    '''
    - key with a value is stored at timestamp
    - when we get, grab the value for key at closest timestamp <= time

    maybe a dict["key"] = [(timestamp, value)] binary search by ts
    '''

    def __init__(self):
        self.keyToCol = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.keyToCol[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        
        def search(timestamp, col):
            # now we'd have a list of tuples (timestamp, value)
            l, r = 0, len(col)

            #[1 2 3]


            while l < r:
                mid = (r + l) // 2

                if col[mid][0] <= timestamp:
                    l = mid + 1
                elif col[mid][0] > timestamp:
                    r = mid 
            
            if l == 0:
                return ""
            return col[l - 1][1]


        return search(timestamp, self.keyToCol[key])
