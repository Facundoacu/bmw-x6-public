import '../globals.css'
import { LateralNavbarNavigation } from '../../shared-frontend/lateral-navbar';
import { Home as HomeIcon, Settings } from 'lucide-react';

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es">
      <body className="bg-gray-100 overflow-x-hidden">
        <main className="flex flex-row min-h-screen">
          {/* Barra lateral fija */}
          <div className="f-full bg-[#0F1A30]">
            <LateralNavbarNavigation
              userName='Roberto Gomez'
              userRole='Secretario Academico'
              darkMode={true}
              navItems={[
                {
                  title: "Inicio",
                  href: "/",
                  icon: <HomeIcon />,
                  active: true,
                },
                {
                  title: "Configuración",
                  href: "/settings",
                  icon: <Settings />,
                },
              ]}
              defaultCollapsed={true}
              className="h-screen"
            />
          </div>

          {/* Contenido de la página */}
          <div className="flex flex-col w-full h-screen bg-white">
            <div className='flex items-center h-[57px] px-8 border-b-1 border-opacity-10 border-gray-200'>
              <h2 className='text-2xl font-bold'>Analitica Guaraní</h2>
            </div>
            {children}
          </div>
        </main>
      </body>
    </html>
  );
}
