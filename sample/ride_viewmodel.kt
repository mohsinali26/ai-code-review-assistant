class RideViewModel : ViewModel() {

    val rideData = MutableLiveData<Ride?>()
    val loading = MutableLiveData<Boolean>()

    fun fetchRide(rideId: String) {
        loading.value = true

        GlobalScope.launch(Dispatchers.IO) {
            try {
                val response = ApiClient.getRide(rideId)
                rideData.postValue(response)
            } catch (e: Exception) {
                Log.e("RideViewModel", "Error fetching ride", e)
            }

            loading.postValue(false)
        }
    }
}