"""Hybrid Core - Núcleo híbrido de Tirrex RPR

Implementa un kernel microservicios que permite:
- Registro dinámico de servicios
- Reinicio aislado sin afectar todo el sistema
- Gestión de estado
"""

import uuid
from typing import Dict, List, Any
from datetime import datetime


class Service:
    """Representa un servicio dentro del kernel híbrido"""
    
    def __init__(self, name: str, version: str = "1.0"):
        self.id = str(uuid.uuid4())
        self.name = name
        self.version = version
        self.status = "initialized"
        self.created_at = datetime.now()
        self.last_heartbeat = datetime.now()
        self.error_count = 0
        self.metadata = {}
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "version": self.version,
            "status": self.status,
            "error_count": self.error_count,
            "created_at": self.created_at.isoformat(),
            "last_heartbeat": self.last_heartbeat.isoformat()
        }


class HybridKernel:
    """Núcleo híbrido que gestiona servicios modulares"""
    
    def __init__(self):
        self.services: Dict[str, Service] = {}
        self.initialized_at = datetime.now()
        self.audit_log: List[Dict[str, Any]] = []
    
    def register_service(self, service_name: str, version: str = "1.0") -> Service:
        """Registra un nuevo servicio en el kernel"""
        service = Service(service_name, version)
        self.services[service.id] = service
        self._log_audit(f"Service registered: {service_name} ({service.id})")
        return service
    
    def unregister_service(self, service_id: str) -> bool:
        """Desregistra un servicio"""
        if service_id in self.services:
            service_name = self.services[service_id].name
            del self.services[service_id]
            self._log_audit(f"Service unregistered: {service_name} ({service_id})")
            return True
        return False
    
    def restart_service(self, service_id: str) -> bool:
        """Reinicia un servicio sin afectar los demás"""
        if service_id in self.services:
            service = self.services[service_id]
            old_status = service.status
            service.status = "restarting"
            # Simulación de reinicio
            service.status = "active"
            service.error_count = 0
            service.last_heartbeat = datetime.now()
            self._log_audit(
                f"Service restarted: {service.name} ({service_id}) - "
                f"Status: {old_status} -> {service.status}"
            )
            return True
        return False
    
    def get_service_status(self, service_id: str) -> Dict[str, Any] | None:
        """Obtiene el estado de un servicio"""
        if service_id in self.services:
            return self.services[service_id].to_dict()
        return None
    
    def get_all_services(self) -> List[Dict[str, Any]]:
        """Lista todos los servicios registrados"""
        return [service.to_dict() for service in self.services.values()]
    
    def mark_service_error(self, service_id: str) -> None:
        """Marca un error en un servicio"""
        if service_id in self.services:
            service = self.services[service_id]
            service.error_count += 1
            service.status = "error" if service.error_count >= 3 else "degraded"
            self._log_audit(
                f"Service error recorded: {service.name} ({service_id}) - "
                f"Total errors: {service.error_count}"
            )
    
    def _log_audit(self, message: str) -> None:
        """Registra un evento en el log de auditoría"""
        self.audit_log.append({
            "timestamp": datetime.now().isoformat(),
            "message": message
        })
    
    def get_audit_log(self, limit: int = 100) -> List[Dict[str, Any]]:
        """Obtiene el log de auditoría"""
        return self.audit_log[-limit:]
    
    def get_kernel_status(self) -> Dict[str, Any]:
        """Retorna el estado general del kernel"""
        total_services = len(self.services)
        active_services = sum(1 for s in self.services.values() if s.status == "active")
        error_services = sum(1 for s in self.services.values() if s.status == "error")
        
        return {
            "initialized_at": self.initialized_at.isoformat(),
            "total_services": total_services,
            "active_services": active_services,
            "error_services": error_services,
            "uptime_seconds": (datetime.now() - self.initialized_at).total_seconds(),
            "health_percentage": (active_services / total_services * 100) if total_services > 0 else 0
        }


if __name__ == "__main__":
    # Ejemplo de uso
    kernel = HybridKernel()
    
    # Registrar servicios
    network_service = kernel.register_service("network", "2.1")
    memory_service = kernel.register_service("memory", "1.5")
    storage_service = kernel.register_service("storage", "3.0")
    
    print("=== Servicios Registrados ===")
    for service in kernel.get_all_services():
        print(f"  - {service['name']} ({service['id']}): {service['status']}")
    
    print("\n=== Estado del Kernel ===")
    status = kernel.get_kernel_status()
    print(f"  Servicios totales: {status['total_services']}")
    print(f"  Servicios activos: {status['active_services']}")
    print(f"  Salud: {status['health_percentage']:.1f}%")
    
    print("\n=== Reiniciando servicio de memoria ===")
    kernel.restart_service(memory_service.id)
    
    print("\n=== Log de Auditoría ===")
    for entry in kernel.get_audit_log():
        print(f"  [{entry['timestamp']}] {entry['message']}")
