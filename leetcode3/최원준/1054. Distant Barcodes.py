#

'''
1. 아이디어 :
가장 자주 등장하는 바코드부터 채워넣는다
우선순위큐(max_heap)사용
2. 시간복잡도 :
    O(n+n+nlogn)

3. 자료구조/알고리즘 :
우선순위큐

'''
class Solution:
    def rearrangeBarcodes(self, barcodes: list[int]) -> list[int]:
        counter = Counter(barcodes)
        max_freq_heap = []
        for barcode, freq in Counter(barcodes).items():
            heapq.heappush(max_freq_heap, [-freq, barcode])
        
        ans = []
        freq, barcode = heapq.heappop(max_freq_heap)
        ans.append(barcode)
        if freq+1 != 0:
            heapq.heappush(max_freq_heap, [freq+1, barcode])
        while max_freq_heap:
            freq1, barcode1 = heapq.heappop(max_freq_heap)
            if ans[-1] == barcode1:
                freq2, barcode2 = heapq.heappop(max_freq_heap)
                ans.append(barcode2)
                heapq.heappush(max_freq_heap, [freq1, barcode1])
                if freq2+1 != 0:
                    heapq.heappush(max_freq_heap, [freq2+1, barcode2])
            else:
                ans.append(barcode1)
                if freq1+1 != 0:
                    heapq.heappush(max_freq_heap, [freq1+1, barcode1])
        return ans


