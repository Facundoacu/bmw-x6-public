'use client'

import React, { useEffect, useState } from 'react'
import Slider from 'react-slick'
import { Incidencia } from '@/types/incidencias.types'
import IncidenciaComponent from './Incidencia'
import 'slick-carousel/slick/slick.css'
import 'slick-carousel/slick/slick-theme.css'

export default function IncidenciasActuales() {
  const [loading, setLoading] = useState(true)
  const [activas, setActivas] = useState<Incidencia[]>([])
  const [inactivas, setInactivas] = useState<Incidencia[]>([])

  useEffect(() => {
    fetch(`${process.env.NEXT_PUBLIC_API_AGENTE}/incidencias`)
      .then((res) => res.json())
      .then((data: Incidencia[]) => {
        setActivas(data.filter((i) => i.estado === 'Activa'))
        setInactivas(data.filter((i) => i.estado === 'Inactiva'))
      })
      .catch((err) => console.error('Error al cargar incidencias:', err))
      .finally(() => setLoading(false))
  }, [])

  const sliderSettings = {
    dots: false,
    infinite: true,
    speed: 500,
    slidesToShow: 1,
    slidesToScroll: 1,
    arrows: true,
    adaptiveHeight: false,
  }

  console.log(activas)
  return (
    <React.Fragment>
      <div className="flex gap-3 h-[180px]">
        <div className="w-1/2 bg-[#444] text-white px-8 py-2 rounded-xl flex items-center justify-center">
          {loading ? (
            <div className="text-center">
              <p className="text-lg font-medium">Cargando incidencias...</p>
            </div>
          ) : activas.length > 0 ? (
            <div className="w-full h-full overflow-hidden">
              <Slider {...sliderSettings}>
                {activas.map((inc, index) => (
                  <div key={inc.id} className="h-[160px] flex items-center">
                    <IncidenciaComponent incidencia={inc} index={index} />
                  </div>
                ))}
              </Slider>
            </div>
          ) : (
            <div className="text-center">
              <p className="text-lg font-medium">No existen incidencias activas</p>
            </div>
          )}
        </div>

        <div className="w-1/2 bg-white text-black px-8 py-2 rounded-xl border border-gray-300 incidencias-blancas flex items-center justify-center">
          {loading ? (
            <div className="text-center">
              <p className="text-lg font-medium">Cargando incidencias...</p>
            </div>
          ) : inactivas.length > 0 ? (
            <div className="w-full h-full overflow-hidden">
              <Slider {...sliderSettings}>
                {inactivas.map((inc, index) => (
                  <div key={inc.id} className="h-[160px] flex items-center">
                    <IncidenciaComponent incidencia={inc} index={index} />
                  </div>
                ))}
              </Slider>
            </div>
          ) : (
            <div className="text-center">
              <p className="text-lg font-medium">No existen incidencias inactivas</p>
            </div>
          )}
        </div>
      </div>
    </React.Fragment>

  )
}
