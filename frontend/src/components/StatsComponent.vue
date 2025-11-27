<script setup>
import { computed } from 'vue'
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale } from 'chart.js'

ChartJS.register(Title, Tooltip, Legend, BarElement, CategoryScale, LinearScale)

const props = defineProps({
  stats: {
    type: Object,
    required: true
  }
})

const activityNames = {
  0: 'Null', 1: 'Standing', 2: 'Sitting', 3: 'Lying', 4: 'Walking',
  5: 'Stairs Up', 6: 'Stairs Down', 7: 'Frontal Elev', 8: 'Knees Bend',
  9: 'Cycling', 10: 'Jogging', 11: 'Running', 12: 'Jump Front'
}

const chartData = computed(() => {
  const labels = Object.keys(props.stats).map(k => activityNames[k] || `Activity ${k}`)
  const data = Object.values(props.stats).map(v => v * 100) // Percentage

  return {
    labels,
    datasets: [{
      label: 'Time Spent (%)',
      data,
      backgroundColor: '#38bdf8',
      borderRadius: 6
    }]
  }
})

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: { display: false },
    tooltip: {
      callbacks: {
        label: (context) => `${context.raw.toFixed(1)}%`
      }
    }
  },
  scales: {
    y: {
      beginAtZero: true,
      grid: { color: '#334155' },
      ticks: { color: '#94a3b8' }
    },
    x: {
      grid: { display: false },
      ticks: { color: '#94a3b8' }
    }
  }
}
</script>

<template>
  <div class="h-80">
    <Bar :data="chartData" :options="chartOptions" />
  </div>
</template>
