import axios from 'axios'

const recommendationApi = axios.create({
  baseURL: '',
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 15000,
})

export function requestRecommendation(preferences) {
  return recommendationApi.post('/webhook/recommend', preferences)
}
