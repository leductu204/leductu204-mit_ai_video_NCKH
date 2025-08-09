import api from './api'

export class VideoService {
  /**
   * Generate a new video
   * @param {Object} params - Video generation parameters
   * @param {string} params.subject - Video subject/topic
   * @param {number} params.duration - Video duration in seconds
   * @param {string} params.voice - TTS voice to use
   * @param {number} params.count - Number of videos to generate
   * @returns {Promise} API response
   */
  static async generateVideo(params) {
    return api.post('/v1/videos', params)
  }

  /**
   * Get user's video history (tasks)
   * @param {Object} options - Query options
   * @param {number} options.page - Page number
   * @param {number} options.page_size - Items per page
   * @returns {Promise} API response
   */
  static async getVideoHistory(options = {}) {
    const params = new URLSearchParams({
      page: options.page || 1,
      page_size: options.page_size || 10
    })
    return api.get(`/v1/tasks?${params}`)
  }

  /**
   * Get video/task status
   * @param {string} taskId - Task ID
   * @returns {Promise} API response
   */
  static async getVideoStatus(taskId) {
    return api.get(`/v1/tasks/${taskId}`)
  }

  /**
   * Download video (this would be handled by the task endpoint)
   * @param {string} taskId - Task ID
   * @returns {Promise} API response with blob
   */
  static async downloadVideo(taskId) {
    // The actual download would be through the task's video URL
    const task = await this.getVideoStatus(taskId)
    if (task.data && task.data.videos && task.data.videos.length > 0) {
      const videoUrl = task.data.videos[0]
      return api.get(videoUrl, { responseType: 'blob' })
    }
    throw new Error('No video available for download')
  }

  /**
   * Delete video/task
   * @param {string} taskId - Task ID
   * @returns {Promise} API response
   */
  static async deleteVideo(taskId) {
    return api.delete(`/v1/tasks/${taskId}`)
  }

  /**
   * Get background music list
   * @returns {Promise} API response
   */
  static async getBgmList() {
    return api.get('/v1/musics')
  }
}

export default VideoService
