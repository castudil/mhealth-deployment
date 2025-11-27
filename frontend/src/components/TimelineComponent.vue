<script setup>
import { computed } from 'vue'

const props = defineProps({
  timeline: {
    type: Array,
    required: true
  }
})

// Map labels to colors and names
const activityMap = {
  0: { name: 'Null', color: 'bg-gray-500' },
  1: { name: 'Standing', color: 'bg-blue-500' },
  2: { name: 'Sitting', color: 'bg-green-500' },
  3: { name: 'Lying', color: 'bg-yellow-500' },
  4: { name: 'Walking', color: 'bg-orange-500' },
  5: { name: 'Stairs Up', color: 'bg-red-500' },
  6: { name: 'Stairs Down', color: 'bg-pink-500' },
  7: { name: 'Frontal Elev', color: 'bg-purple-500' },
  8: { name: 'Knees Bend', color: 'bg-indigo-500' },
  9: { name: 'Cycling', color: 'bg-teal-500' },
  10: { name: 'Jogging', color: 'bg-cyan-500' },
  11: { name: 'Running', color: 'bg-emerald-500' },
  12: { name: 'Jump Front', color: 'bg-lime-500' }
}

const totalDuration = computed(() => {
  if (props.timeline.length === 0) return 0
  return props.timeline[props.timeline.length - 1].end
})

const getWidth = (segment) => {
  const duration = segment.end - segment.start
  return (duration / totalDuration.value) * 100 + '%'
}
</script>

<template>
  <div class="relative h-24 bg-gray-800 rounded-lg overflow-hidden flex">
    <div 
      v-for="(segment, index) in timeline" 
      :key="index"
      :class="['h-full transition-all hover:opacity-80', activityMap[segment.activity]?.color || 'bg-gray-600']"
      :style="{ width: getWidth(segment) }"
      :title="`${activityMap[segment.activity]?.name || 'Unknown'} (${segment.start.toFixed(1)}s - ${segment.end.toFixed(1)}s)`"
    ></div>
  </div>
  
  <div class="mt-6 flex flex-wrap gap-4 justify-center">
    <div v-for="(info, id) in activityMap" :key="id" class="flex items-center space-x-2">
      <div :class="['w-4 h-4 rounded-full', info.color]"></div>
      <span class="text-sm text-gray-400">{{ info.name }}</span>
    </div>
  </div>
</template>
