class Solution {
public:
    int firstOcc(vector<int>& nums, int target){
        int first = -1;
        int s= 0;
        int e= nums.size()-1;
        while (s<=e){
            int mid = s+(e-s)/2;
            if (nums[mid] == target){
                first= mid;
                e = mid-1;
            }
            else if(nums[mid] < target){
                s = mid+1;
            }
            else{
                e = mid-1;
            }
        }
        return first;
    }

    int lastOcc(vector<int>& nums, int target){
        int first = -1;
        int s= 0;
        int e= nums.size()-1;
        while (s<=e){
            int mid = s+(e-s)/2;
            if (nums[mid] == target){
                first= mid;
                s = mid+1;
            }
            else if(nums[mid] < target){
                s = mid+1;
            }
            else{
                e = mid-1;
            }
        }
        return first;
    }

    vector<int> searchRange(vector<int>& nums, int target) {
        int first = firstOcc(nums, target);
        if (first == -1){
            return {-1, -1};
        }
        int last = lastOcc(nums, target);
        return{first, last};
    }
};
