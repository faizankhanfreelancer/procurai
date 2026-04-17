import { useState } from 'react'
import { 
  Sprout, 
  Droplets, 
  Thermometer, 
  CloudRain, 
  FlaskConical, 
  TrendingUp, 
  Info,
  Leaf,
  BarChart3,
  Brain,
  CheckCircle2,
  AlertCircle
} from 'lucide-react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Slider } from '@/components/ui/slider'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Badge } from '@/components/ui/badge'
import { Separator } from '@/components/ui/separator'

import { Progress } from '@/components/ui/progress'
import { Alert, AlertDescription } from '@/components/ui/alert'
import { 
  Dialog, 
  DialogContent, 
  DialogHeader, 
  DialogTitle, 
  DialogDescription 
} from '@/components/ui/dialog'
import './App.css'

// Types
interface PredictionResult {
  recommended_crop: string
  confidence: number
  top_3_crops: Array<{ crop: string; confidence: number }>
  model_used: string
  explanation: string
  input_features: Record<string, number>
}

interface FertilizerRecommendation {
  crop: string
  N_deficit: number
  P_deficit: number
  K_deficit: number
  fertilizer_suggestions: string[]
  organic_alternatives: string[]
}

interface ProfitabilityAnalysis {
  crop: string
  estimated_yield_tons: number
  market_price_per_ton: number
  estimated_revenue: number
  cultivation_cost: number
  estimated_profit: number
  profit_margin: number
  roi_percentage: number
}

// Crop images mapping
const cropImages: Record<string, string> = {
  rice: '🌾',
  maize: '🌽',
  chickpea: '🫘',
  kidneybeans: '🫘',
  pigeonpeas: '🫘',
  mothbeans: '🫘',
  mungbean: '🫘',
  blackgram: '🫘',
  lentil: '🫘',
  pomegranate: '🍎',
  banana: '🍌',
  mango: '🥭',
  grapes: '🍇',
  watermelon: '🍉',
  muskmelon: '🍈',
  apple: '🍎',
  orange: '🍊',
  papaya: '🥭',
  coconut: '🥥',
  cotton: '🌿',
  jute: '🌿',
  coffee: '☕'
}

function App() {
  // Form state
  const [N, setN] = useState<number>(50)
  const [P, setP] = useState<number>(50)
  const [K, setK] = useState<number>(50)
  const [temperature, setTemperature] = useState<number>(25)
  const [humidity, setHumidity] = useState<number>(60)
  const [ph, setPh] = useState<number>(6.5)
  const [rainfall, setRainfall] = useState<number>(100)
  
  // Location-based state
  const [location, setLocation] = useState<string>('')
  const [latitude, setLatitude] = useState<string>('')
  const [longitude, setLongitude] = useState<string>('')
  const [locationPrediction, setLocationPrediction] = useState<any>(null)
  
  // Results state
  const [prediction, setPrediction] = useState<PredictionResult | null>(null)
  const [fertilizer, setFertilizer] = useState<FertilizerRecommendation | null>(null)
  const [profitability, setProfitability] = useState<ProfitabilityAnalysis | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [activeTab, setActiveTab] = useState('input')
  const [showInfo, setShowInfo] = useState(false)

  // Mock API call (in production, this would call the FastAPI backend)
  const predictCrop = async () => {
    setLoading(true)
    setError(null)
    
    try {
      // Simulate API delay
      await new Promise(resolve => setTimeout(resolve, 1500))
      
      // Mock prediction logic based on input ranges
      const inputFeatures = { N, P, K, temperature, humidity, ph, rainfall }
      
      // Simple rule-based prediction for demo
      let recommendedCrop = 'rice'
      let confidence = 0.85
      
      if (rainfall > 150 && humidity > 70) {
        recommendedCrop = 'rice'
        confidence = 0.92
      } else if (temperature > 25 && rainfall < 80) {
        recommendedCrop = 'cotton'
        confidence = 0.78
      } else if (ph > 6.5 && N > 80) {
        recommendedCrop = 'maize'
        confidence = 0.81
      } else if (temperature < 20 && rainfall > 100) {
        recommendedCrop = 'apple'
        confidence = 0.75
      } else if (humidity > 70 && temperature > 25) {
        recommendedCrop = 'banana'
        confidence = 0.83
      }
      
      const mockPrediction: PredictionResult = {
        recommended_crop: recommendedCrop,
        confidence: confidence,
        top_3_crops: [
          { crop: recommendedCrop, confidence: confidence },
          { crop: 'maize', confidence: confidence * 0.7 },
          { crop: 'cotton', confidence: confidence * 0.5 }
        ],
        model_used: 'Random Forest',
        explanation: `${recommendedCrop.charAt(0).toUpperCase() + recommendedCrop.slice(1)} is recommended with ${(confidence * 100).toFixed(0)}% confidence due to optimal soil nutrients and favorable climate conditions in your field.`,
        input_features: inputFeatures
      }
      
      const mockFertilizer: FertilizerRecommendation = {
        crop: recommendedCrop,
        N_deficit: Math.max(0, 100 - N),
        P_deficit: Math.max(0, 60 - P),
        K_deficit: Math.max(0, 80 - K),
        fertilizer_suggestions: [
          `Add ${Math.max(0, 100 - N).toFixed(0)} kg/ha of Urea for nitrogen deficiency`,
          `Add ${Math.max(0, 60 - P).toFixed(0)} kg/ha of SSP for phosphorus`,
          `Add ${Math.max(0, 80 - K).toFixed(0)} kg/ha of MOP for potassium`
        ],
        organic_alternatives: [
          'Incorporate composted farmyard manure',
          'Use green manure crops like dhaincha',
          'Apply vermicompost for micronutrients'
        ]
      }
      
      const marketPrices: Record<string, number> = {
        rice: 400, maize: 200, cotton: 1500, apple: 900, banana: 350
      }
      
      const yields: Record<string, number> = {
        rice: 6, maize: 8, cotton: 2.5, apple: 25, banana: 40
      }
      
      const costs: Record<string, number> = {
        rice: 800, maize: 600, cotton: 900, apple: 2200, banana: 1500
      }
      
      const price = marketPrices[recommendedCrop] || 500
      const yield_ = yields[recommendedCrop] || 5
      const cost = costs[recommendedCrop] || 1000
      const revenue = yield_ * price
      const profit = revenue - cost
      
      const mockProfitability: ProfitabilityAnalysis = {
        crop: recommendedCrop,
        estimated_yield_tons: yield_,
        market_price_per_ton: price,
        estimated_revenue: revenue,
        cultivation_cost: cost,
        estimated_profit: profit,
        profit_margin: (profit / revenue) * 100,
        roi_percentage: (profit / cost) * 100
      }
      
      setPrediction(mockPrediction)
      setFertilizer(mockFertilizer)
      setProfitability(mockProfitability)
      setActiveTab('results')
    } catch (err) {
      setError('Failed to get prediction. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  const resetForm = () => {
    setN(50)
    setP(50)
    setK(50)
    setTemperature(25)
    setHumidity(60)
    setPh(6.5)
    setRainfall(100)
    setPrediction(null)
    setFertilizer(null)
    setProfitability(null)
    setActiveTab('input')
  }

  const predictByLocation = async () => {
    if (!location.trim()) {
      setError('Please enter a location')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const payload: any = {
        location: location.trim()
      }

      if (latitude) payload.latitude = parseFloat(latitude)
      if (longitude) payload.longitude = parseFloat(longitude)
      
      payload.N = N
      payload.P = P
      payload.K = K

      const response = await fetch('/api/predict-by-location', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Failed to get location-based prediction')
      }

      const data = await response.json()
      setLocationPrediction(data)
      setActiveTab('location-results')
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to get location-based prediction')
    } finally {
      setLoading(false)
    }
  }

  const resetLocationForm = () => {
    setLocation('')
    setLatitude('')
    setLongitude('')
    setLocationPrediction(null)
    setError(null)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 via-emerald-50 to-teal-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-md border-b border-green-100 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center gap-3">
              <div className="bg-gradient-to-br from-green-500 to-emerald-600 p-2 rounded-xl">
                <Sprout className="h-6 w-6 text-white" />
              </div>
              <div>
                <h1 className="text-xl font-bold bg-gradient-to-r from-green-700 to-emerald-600 bg-clip-text text-transparent">
                  Crop Recommendation Agent
                </h1>
                <p className="text-xs text-gray-500">AI-Powered Agricultural Intelligence</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <Button variant="ghost" size="sm" onClick={() => setShowInfo(true)}>
                <Info className="h-4 w-4 mr-1" />
                About
              </Button>
              <Badge variant="secondary" className="bg-green-100 text-green-700">
                <Brain className="h-3 w-3 mr-1" />
                ML Powered
              </Badge>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="space-y-6">
          <TabsList className="grid w-full max-w-2xl mx-auto grid-cols-3">
            <TabsTrigger value="input">
              <FlaskConical className="h-4 w-4 mr-2" />
              Input Data
            </TabsTrigger>
            <TabsTrigger value="location">
              <Droplets className="h-4 w-4 mr-2" />
              Location
            </TabsTrigger>
            <TabsTrigger value="results" disabled={!prediction}>
              <BarChart3 className="h-4 w-4 mr-2" />
              Results
            </TabsTrigger>
          </TabsList>

          {/* Input Tab */}
          <TabsContent value="input" className="space-y-6">
            {/* Welcome Card */}
            <Card className="border-green-100 bg-gradient-to-r from-green-50 to-emerald-50">
              <CardContent className="pt-6">
                <div className="flex items-start gap-4">
                  <div className="bg-green-500 p-3 rounded-xl">
                    <Leaf className="h-6 w-6 text-white" />
                  </div>
                  <div>
                    <h2 className="text-lg font-semibold text-green-900">
                      Smart Crop Recommendation System
                    </h2>
                    <p className="text-green-700 mt-1">
                      Enter your soil and environmental parameters to get AI-powered crop recommendations 
                      with profitability analysis and fertilizer suggestions.
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Input Form */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
              {/* Soil Nutrients */}
              <Card className="border-green-100">
                <CardHeader className="bg-gradient-to-r from-amber-50 to-orange-50">
                  <CardTitle className="flex items-center gap-2 text-amber-800">
                    <FlaskConical className="h-5 w-5" />
                    Soil Nutrients (NPK)
                  </CardTitle>
                  <CardDescription>Enter soil nutrient levels in mg/kg</CardDescription>
                </CardHeader>
                <CardContent className="space-y-6 pt-6">
                  {/* Nitrogen */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <span className="bg-blue-100 text-blue-700 px-2 py-0.5 rounded text-sm font-medium">N</span>
                        Nitrogen
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{N} mg/kg</span>
                    </div>
                    <Slider value={[N]} onValueChange={(v) => setN(v[0])} min={0} max={200} step={1} />
                    <Input type="number" value={N} onChange={(e) => setN(Number(e.target.value))} className="w-24" />
                  </div>

                  {/* Phosphorus */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <span className="bg-amber-100 text-amber-700 px-2 py-0.5 rounded text-sm font-medium">P</span>
                        Phosphorus
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{P} mg/kg</span>
                    </div>
                    <Slider value={[P]} onValueChange={(v) => setP(v[0])} min={0} max={200} step={1} />
                    <Input type="number" value={P} onChange={(e) => setP(Number(e.target.value))} className="w-24" />
                  </div>

                  {/* Potassium */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <span className="bg-purple-100 text-purple-700 px-2 py-0.5 rounded text-sm font-medium">K</span>
                        Potassium
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{K} mg/kg</span>
                    </div>
                    <Slider value={[K]} onValueChange={(v) => setK(v[0])} min={0} max={200} step={1} />
                    <Input type="number" value={K} onChange={(e) => setK(Number(e.target.value))} className="w-24" />
                  </div>
                </CardContent>
              </Card>

              {/* Environmental Conditions */}
              <Card className="border-green-100">
                <CardHeader className="bg-gradient-to-r from-sky-50 to-blue-50">
                  <CardTitle className="flex items-center gap-2 text-sky-800">
                    <CloudRain className="h-5 w-5" />
                    Environmental Conditions
                  </CardTitle>
                  <CardDescription>Enter climate and weather parameters</CardDescription>
                </CardHeader>
                <CardContent className="space-y-6 pt-6">
                  {/* Temperature */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <Thermometer className="h-4 w-4 text-red-500" />
                        Temperature
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{temperature}°C</span>
                    </div>
                    <Slider value={[temperature]} onValueChange={(v) => setTemperature(v[0])} min={0} max={50} step={0.5} />
                    <Input type="number" value={temperature} onChange={(e) => setTemperature(Number(e.target.value))} className="w-24" />
                  </div>

                  {/* Humidity */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <Droplets className="h-4 w-4 text-blue-500" />
                        Humidity
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{humidity}%</span>
                    </div>
                    <Slider value={[humidity]} onValueChange={(v) => setHumidity(v[0])} min={0} max={100} step={1} />
                    <Input type="number" value={humidity} onChange={(e) => setHumidity(Number(e.target.value))} className="w-24" />
                  </div>

                  {/* pH */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <span className="bg-green-100 text-green-700 px-2 py-0.5 rounded text-sm font-medium">pH</span>
                        Soil pH
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{ph}</span>
                    </div>
                    <Slider value={[ph]} onValueChange={(v) => setPh(v[0])} min={0} max={14} step={0.1} />
                    <Input type="number" value={ph} onChange={(e) => setPh(Number(e.target.value))} className="w-24" />
                  </div>

                  {/* Rainfall */}
                  <div className="space-y-3">
                    <div className="flex justify-between items-center">
                      <Label className="flex items-center gap-2">
                        <CloudRain className="h-4 w-4 text-sky-500" />
                        Annual Rainfall
                      </Label>
                      <span className="text-sm font-medium text-gray-700">{rainfall} mm</span>
                    </div>
                    <Slider value={[rainfall]} onValueChange={(v) => setRainfall(v[0])} min={0} max={500} step={5} />
                    <Input type="number" value={rainfall} onChange={(e) => setRainfall(Number(e.target.value))} className="w-24" />
                  </div>
                </CardContent>
              </Card>
            </div>

            {/* Action Buttons */}
            <div className="flex justify-center gap-4">
              <Button 
                variant="outline" 
                onClick={resetForm}
                className="px-8"
              >
                Reset
              </Button>
              <Button 
                onClick={predictCrop}
                disabled={loading}
                className="px-8 bg-gradient-to-r from-green-600 to-emerald-600 hover:from-green-700 hover:to-emerald-700"
              >
                {loading ? (
                  <>
                    <div className="animate-spin mr-2 h-4 w-4 border-2 border-white border-t-transparent rounded-full" />
                    Analyzing...
                  </>
                ) : (
                  <>
                    <Brain className="h-4 w-4 mr-2" />
                    Get Recommendation
                  </>
                )}
              </Button>
            </div>

            {error && (
              <Alert variant="destructive">
                <AlertCircle className="h-4 w-4" />
                <AlertDescription>{error}</AlertDescription>
              </Alert>
            )}
          </TabsContent>

          {/* Location Tab */}
          <TabsContent value="location" className="space-y-6">
            {/* Location Welcome Card */}
            <Card className="border-blue-100 bg-gradient-to-r from-blue-50 to-cyan-50">
              <CardContent className="pt-6">
                <div className="flex items-start gap-4">
                  <div className="bg-blue-500 p-3 rounded-xl">
                    <Droplets className="h-6 w-6 text-white" />
                  </div>
                  <div>
                    <h2 className="text-lg font-semibold text-blue-900">
                      Location-Based Crop Prediction
                    </h2>
                    <p className="text-blue-700 mt-1">
                      Enter a location and we'll automatically fetch weather data to recommend the best crops for that region.
                    </p>
                  </div>
                </div>
              </CardContent>
            </Card>

            {/* Location Input Card */}
            <Card>
              <CardHeader>
                <CardTitle className="text-blue-600">Enter Location Details</CardTitle>
              </CardHeader>
              <CardContent className="space-y-6">
                {/* Location Name */}
                <div>
                  <Label htmlFor="location" className="text-gray-700 font-medium">
                    Location (City, Region, or Country) *
                  </Label>
                  <Input
                    id="location"
                    placeholder="e.g., Mardan, KPK, Pakistan"
                    value={location}
                    onChange={(e) => setLocation(e.target.value)}
                    className="mt-2"
                  />
                </div>

                {/* GPS Coordinates (Optional) */}
                <div className="grid grid-cols-2 gap-4">
                  <div>
                    <Label htmlFor="latitude" className="text-gray-700 font-medium">
                      Latitude (Optional)
                    </Label>
                    <Input
                      id="latitude"
                      placeholder="e.g., 34.2176"
                      value={latitude}
                      onChange={(e) => setLatitude(e.target.value)}
                      className="mt-2"
                      type="number"
                      step="0.0001"
                    />
                  </div>
                  <div>
                    <Label htmlFor="longitude" className="text-gray-700 font-medium">
                      Longitude (Optional)
                    </Label>
                    <Input
                      id="longitude"
                      placeholder="e.g., 71.4260"
                      value={longitude}
                      onChange={(e) => setLongitude(e.target.value)}
                      className="mt-2"
                      type="number"
                      step="0.0001"
                    />
                  </div>
                </div>

                {/* Soil Data (Optional) */}
                <div>
                  <Label className="text-gray-700 font-medium mb-3 block">Soil Data (Optional)</Label>
                  <p className="text-sm text-gray-500 mb-4">If you don't provide soil data, we'll use default values</p>
                  
                  <div className="grid grid-cols-3 gap-4">
                    {/* N */}
                    <div>
                      <Label className="text-sm text-gray-600">Nitrogen (N)</Label>
                      <div className="flex items-center gap-2 mt-2">
                        <Slider
                          value={[N]}
                          onValueChange={(val) => setN(val[0])}
                          min={0}
                          max={200}
                          step={1}
                          className="flex-1"
                        />
                        <span className="text-sm font-semibold w-12">{N}</span>
                      </div>
                    </div>

                    {/* P */}
                    <div>
                      <Label className="text-sm text-gray-600">Phosphorus (P)</Label>
                      <div className="flex items-center gap-2 mt-2">
                        <Slider
                          value={[P]}
                          onValueChange={(val) => setP(val[0])}
                          min={0}
                          max={200}
                          step={1}
                          className="flex-1"
                        />
                        <span className="text-sm font-semibold w-12">{P}</span>
                      </div>
                    </div>

                    {/* K */}
                    <div>
                      <Label className="text-sm text-gray-600">Potassium (K)</Label>
                      <div className="flex items-center gap-2 mt-2">
                        <Slider
                          value={[K]}
                          onValueChange={(val) => setK(val[0])}
                          min={0}
                          max={200}
                          step={1}
                          className="flex-1"
                        />
                        <span className="text-sm font-semibold w-12">{K}</span>
                      </div>
                    </div>
                  </div>
                </div>

                {/* Error Message */}
                {error && (
                  <Alert variant="destructive">
                    <AlertCircle className="h-4 w-4" />
                    <AlertDescription>{error}</AlertDescription>
                  </Alert>
                )}

                {/* Action Buttons */}
                <div className="flex gap-3 pt-4">
                  <Button
                    onClick={predictByLocation}
                    disabled={loading || !location.trim()}
                    className="flex-1 bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-600 hover:to-cyan-600"
                  >
                    {loading ? (
                      <>
                        <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2" />
                        Predicting...
                      </>
                    ) : (
                      <>
                        <Thermometer className="h-4 w-4 mr-2" />
                        Predict by Location
                      </>
                    )}
                  </Button>
                  <Button
                    variant="outline"
                    onClick={resetLocationForm}
                  >
                    Reset
                  </Button>
                </div>
              </CardContent>
            </Card>

            {/* Location Results */}
            {locationPrediction && (
              <Card className="border-green-200 bg-gradient-to-br from-green-50 to-emerald-50">
                <CardContent className="pt-8 pb-8">
                  <div className="text-center space-y-4">
                    <div className="text-6xl">
                      {cropImages[locationPrediction.recommended_crop] || '🌾'}
                    </div>
                    <div>
                      <h2 className="text-3xl font-bold text-green-900">
                        {locationPrediction.recommended_crop.charAt(0).toUpperCase() + locationPrediction.recommended_crop.slice(1)}
                      </h2>
                      <p className="text-gray-600 mt-2">
                        Recommended for {locationPrediction.location}
                      </p>
                    </div>

                    <div className="bg-white rounded-lg p-4 mt-4">
                      <div className="flex items-center justify-between mb-2">
                        <span className="text-gray-600">Confidence Score</span>
                        <span className="text-2xl font-bold text-green-600">
                          {(locationPrediction.confidence * 100).toFixed(1)}%
                        </span>
                      </div>
                      <Progress value={locationPrediction.confidence * 100} className="h-2" />
                    </div>

                    <Alert className="bg-blue-50 border-blue-200 text-blue-800">
                      <AlertCircle className="h-4 w-4" />
                      <AlertDescription>
                        <strong>Seasonal Info:</strong> {locationPrediction.seasonal_info}
                      </AlertDescription>
                    </Alert>

                    <div className="bg-white rounded-lg p-4">
                      <p className="text-gray-700">{locationPrediction.explanation}</p>
                    </div>

                    {/* Weather Data */}
                    <div className="grid grid-cols-3 gap-3 mt-4">
                      <div className="bg-white rounded-lg p-3">
                        <p className="text-xs text-gray-600">Temperature</p>
                        <p className="text-lg font-bold text-orange-600">
                          {locationPrediction.weather_data.temperature.toFixed(1)}°C
                        </p>
                      </div>
                      <div className="bg-white rounded-lg p-3">
                        <p className="text-xs text-gray-600">Humidity</p>
                        <p className="text-lg font-bold text-blue-600">
                          {locationPrediction.weather_data.humidity}%
                        </p>
                      </div>
                      <div className="bg-white rounded-lg p-3">
                        <p className="text-xs text-gray-600">Rainfall</p>
                        <p className="text-lg font-bold text-cyan-600">
                          {locationPrediction.weather_data.rainfall.toFixed(1)} mm
                        </p>
                      </div>
                    </div>

                    {/* Top 3 Crops */}
                    {locationPrediction.top_3_crops && locationPrediction.top_3_crops.length > 0 && (
                      <div className="bg-white rounded-lg p-4 mt-4">
                        <h3 className="font-semibold text-gray-700 mb-3">Top 3 Recommended Crops</h3>
                        <div className="space-y-2">
                          {locationPrediction.top_3_crops.map((crop: any, idx: number) => (
                            <div key={idx} className="flex items-center justify-between">
                              <span className="flex items-center gap-2">
                                <span className="text-2xl">{cropImages[crop.crop] || '🌾'}</span>
                                <span className="capitalize">{crop.crop}</span>
                              </span>
                              <span className="font-semibold text-green-600">
                                {(crop.confidence * 100).toFixed(1)}%
                              </span>
                            </div>
                          ))}
                        </div>
                      </div>
                    )}

                    <p className="text-xs text-gray-500 mt-4">
                      Data Source: {locationPrediction.weather_data.description} | 
                      Soil Data: {locationPrediction.soil_data_source}
                    </p>
                  </div>
                </CardContent>
              </Card>
            )}
          </TabsContent>

          {/* Results Tab */}
          <TabsContent value="results" className="space-y-6">
            {prediction && (
              <>
                {/* Main Recommendation */}
                <Card className="border-green-200 bg-gradient-to-br from-green-50 to-emerald-50">
                  <CardContent className="pt-8 pb-8">
                    <div className="text-center">
                      <div className="text-8xl mb-4">{cropImages[prediction.recommended_crop] || '🌱'}</div>
                      <h2 className="text-3xl font-bold text-green-800 capitalize mb-2">
                        {prediction.recommended_crop}
                      </h2>
                      <div className="flex items-center justify-center gap-2 mb-4">
                        <Badge className="bg-green-500 text-white text-lg px-4 py-1">
                          {(prediction.confidence * 100).toFixed(0)}% Match
                        </Badge>
                        <Badge variant="outline" className="text-green-700">
                          {prediction.model_used}
                        </Badge>
                      </div>
                      <p className="text-green-700 max-w-2xl mx-auto">
                        {prediction.explanation}
                      </p>
                    </div>
                  </CardContent>
                </Card>

                {/* Top 3 Crops */}
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  {prediction.top_3_crops.map((crop, idx) => (
                    <Card key={crop.crop} className={idx === 0 ? 'border-green-300 bg-green-50/50' : 'border-gray-200'}>
                      <CardContent className="pt-6 text-center">
                        <div className="text-4xl mb-2">{cropImages[crop.crop] || '🌱'}</div>
                        <h3 className="font-semibold capitalize">{crop.crop}</h3>
                        <Progress value={crop.confidence * 100} className="mt-2" />
                        <p className="text-sm text-gray-500 mt-1">{(crop.confidence * 100).toFixed(0)}% confidence</p>
                      </CardContent>
                    </Card>
                  ))}
                </div>

                {/* Detailed Analysis */}
                <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                  {/* Fertilizer Recommendations */}
                  {fertilizer && (
                    <Card className="border-amber-100">
                      <CardHeader className="bg-gradient-to-r from-amber-50 to-orange-50">
                        <CardTitle className="flex items-center gap-2 text-amber-800">
                          <FlaskConical className="h-5 w-5" />
                          Fertilizer Recommendations
                        </CardTitle>
                      </CardHeader>
                      <CardContent className="space-y-4 pt-4">
                        <div className="grid grid-cols-3 gap-2">
                          <div className="bg-blue-50 p-3 rounded-lg text-center">
                            <p className="text-xs text-blue-600">N Deficit</p>
                            <p className="text-lg font-bold text-blue-700">{fertilizer.N_deficit.toFixed(0)}</p>
                            <p className="text-xs text-blue-500">kg/ha</p>
                          </div>
                          <div className="bg-amber-50 p-3 rounded-lg text-center">
                            <p className="text-xs text-amber-600">P Deficit</p>
                            <p className="text-lg font-bold text-amber-700">{fertilizer.P_deficit.toFixed(0)}</p>
                            <p className="text-xs text-amber-500">kg/ha</p>
                          </div>
                          <div className="bg-purple-50 p-3 rounded-lg text-center">
                            <p className="text-xs text-purple-600">K Deficit</p>
                            <p className="text-lg font-bold text-purple-700">{fertilizer.K_deficit.toFixed(0)}</p>
                            <p className="text-xs text-purple-500">kg/ha</p>
                          </div>
                        </div>
                        
                        <div>
                          <h4 className="font-medium text-gray-700 mb-2">Suggested Fertilizers</h4>
                          <ul className="space-y-2">
                            {fertilizer.fertilizer_suggestions.map((suggestion, idx) => (
                              <li key={idx} className="flex items-start gap-2 text-sm">
                                <CheckCircle2 className="h-4 w-4 text-green-500 mt-0.5 flex-shrink-0" />
                                <span>{suggestion}</span>
                              </li>
                            ))}
                          </ul>
                        </div>
                        
                        <div>
                          <h4 className="font-medium text-gray-700 mb-2">Organic Alternatives</h4>
                          <ul className="space-y-2">
                            {fertilizer.organic_alternatives.map((alt, idx) => (
                              <li key={idx} className="flex items-start gap-2 text-sm">
                                <Leaf className="h-4 w-4 text-green-500 mt-0.5 flex-shrink-0" />
                                <span>{alt}</span>
                              </li>
                            ))}
                          </ul>
                        </div>
                      </CardContent>
                    </Card>
                  )}

                  {/* Profitability Analysis */}
                  {profitability && (
                    <Card className="border-green-100">
                      <CardHeader className="bg-gradient-to-r from-green-50 to-emerald-50">
                        <CardTitle className="flex items-center gap-2 text-green-800">
                          <TrendingUp className="h-5 w-5" />
                          Profitability Analysis
                        </CardTitle>
                      </CardHeader>
                      <CardContent className="space-y-4 pt-4">
                        <div className="grid grid-cols-2 gap-3">
                          <div className="bg-green-50 p-3 rounded-lg">
                            <p className="text-xs text-green-600">Est. Yield</p>
                            <p className="text-lg font-bold text-green-700">{profitability.estimated_yield_tons} tons</p>
                            <p className="text-xs text-green-500">per hectare</p>
                          </div>
                          <div className="bg-blue-50 p-3 rounded-lg">
                            <p className="text-xs text-blue-600">Market Price</p>
                            <p className="text-lg font-bold text-blue-700">${profitability.market_price_per_ton}</p>
                            <p className="text-xs text-blue-500">per ton</p>
                          </div>
                          <div className="bg-emerald-50 p-3 rounded-lg">
                            <p className="text-xs text-emerald-600">Est. Revenue</p>
                            <p className="text-lg font-bold text-emerald-700">${profitability.estimated_revenue.toLocaleString()}</p>
                          </div>
                          <div className="bg-orange-50 p-3 rounded-lg">
                            <p className="text-xs text-orange-600">Cultivation Cost</p>
                            <p className="text-lg font-bold text-orange-700">${profitability.cultivation_cost.toLocaleString()}</p>
                          </div>
                        </div>
                        
                        <Separator />
                        
                        <div className="bg-gradient-to-r from-green-100 to-emerald-100 p-4 rounded-lg">
                          <div className="flex justify-between items-center mb-2">
                            <span className="text-green-800 font-medium">Estimated Profit</span>
                            <span className="text-2xl font-bold text-green-700">
                              ${profitability.estimated_profit.toLocaleString()}
                            </span>
                          </div>
                          <div className="flex justify-between text-sm">
                            <span className="text-green-600">Profit Margin: {profitability.profit_margin}%</span>
                            <span className="text-green-600">ROI: {profitability.roi_percentage}%</span>
                          </div>
                        </div>
                      </CardContent>
                    </Card>
                  )}
                </div>

                {/* Action Buttons */}
                <div className="flex justify-center gap-4">
                  <Button variant="outline" onClick={() => setActiveTab('input')}>
                    Back to Input
                  </Button>
                  <Button onClick={resetForm} className="bg-gradient-to-r from-green-600 to-emerald-600">
                    <Sprout className="h-4 w-4 mr-2" />
                    New Recommendation
                  </Button>
                </div>
              </>
            )}
          </TabsContent>
        </Tabs>
      </main>

      {/* Info Dialog */}
      <Dialog open={showInfo} onOpenChange={setShowInfo}>
        <DialogContent className="max-w-2xl">
          <DialogHeader>
            <DialogTitle className="flex items-center gap-2">
              <Sprout className="h-5 w-5 text-green-600" />
              About Crop Recommendation Agent
            </DialogTitle>
            <DialogDescription>
              AI-powered agricultural decision support system
            </DialogDescription>
          </DialogHeader>
          <div className="space-y-4 text-sm">
            <p>
              The Crop Recommendation Agent uses advanced Machine Learning algorithms (Random Forest, 
              XGBoost, and Neural Networks) to recommend the most suitable crops based on your 
              soil and environmental conditions.
            </p>
            <div className="grid grid-cols-2 gap-4">
              <div className="bg-green-50 p-3 rounded-lg">
                <h4 className="font-medium text-green-800 mb-1">Input Parameters</h4>
                <ul className="text-green-700 space-y-1">
                  <li>• Nitrogen (N) - mg/kg</li>
                  <li>• Phosphorus (P) - mg/kg</li>
                  <li>• Potassium (K) - mg/kg</li>
                  <li>• Temperature - °C</li>
                  <li>• Humidity - %</li>
                  <li>• Soil pH</li>
                  <li>• Rainfall - mm</li>
                </ul>
              </div>
              <div className="bg-blue-50 p-3 rounded-lg">
                <h4 className="font-medium text-blue-800 mb-1">Output Features</h4>
                <ul className="text-blue-700 space-y-1">
                  <li>• Crop recommendation</li>
                  <li>• Confidence score</li>
                  <li>• Fertilizer suggestions</li>
                  <li>• Profitability analysis</li>
                  <li>• Organic alternatives</li>
                  <li>• ROI calculation</li>
                </ul>
              </div>
            </div>
            <p className="text-gray-500 text-xs">
              This system supports 22 different crops including cereals, pulses, fruits, and commercial crops.
              The ML models are trained on agricultural research data and achieve over 80% accuracy.
            </p>
          </div>
        </DialogContent>
      </Dialog>

      {/* Footer */}
      <footer className="bg-white border-t border-green-100 mt-12">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6">
          <div className="flex flex-col md:flex-row justify-between items-center gap-4">
            <div className="flex items-center gap-2">
              <Sprout className="h-5 w-5 text-green-600" />
              <span className="text-gray-600">AI-Powered Crop Recommendation Agent</span>
            </div>
            <div className="flex items-center gap-4 text-sm text-gray-500">
              <span>© 2024 Crop Agent</span>
              <span>•</span>
              <span>ML Models: Random Forest, XGBoost, Neural Network</span>
              <span>•</span>
              <span>22 Crops Supported</span>
            </div>
          </div>
        </div>
      </footer>
    </div>
  )
}

export default App
