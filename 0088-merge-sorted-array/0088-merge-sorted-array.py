class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        n1 = m - 1 #length
        n2 = n - 1 #lenght
        p = m + n - 1  #total length

        while n2 >= 0: #jab tak n2 bada hai zero se
            if n1 >= 0 and nums1[n1] > nums2[n2]: #agr n1 0 se bada h and nums1 ka last ele bada hai nums2 ke last ele se
                nums1[p] = nums1[n1] #to nums1 ke last ele mai nums1 ka nums 1 ka last ele dal do
                n1 -= 1 #or uski legth ek minus kardo
            else: #else mai agr nums1 ka last ele chota hai nusm2 se 
                nums1[p] = nums2[n2] # to nums1 ke last elepar nums 2 ka last ele dal do 
                n2 -= 1  #or nums ko minus kardo
            p -= 1 #or lst mai total ele ko bhi minus kardo