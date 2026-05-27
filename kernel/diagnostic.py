"""Diagnostic Engine - Motor de diagnóstico de Tirrex RPR

Implementa scanning automático para:
- Detección de módulos dañados
- Verificación de integridad
- Detección de vulnerabilidades conocidas
"""

import hashlib
from typing import Dict, List, Any
from datetime import datetime
from enum import Enum


class ModuleStatus(Enum):
    """Estados posibles de un módulo"""
    ACTIVE = "active"
    DEGRADED = "degraded"
    DAMAGED = "damaged"
    DEPRECATED = "deprecated"
    VULNERABLE = "vulnerable"


class SeverityLevel(Enum):
    """Niveles de severidad de vulnerabilidades"""
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4


class Module:
    """Representa un módulo del sistema"""
    
    def __init__(self, name: str, version: str, checksum: str = ""):
        self.name = name
        self.version = version
        self.checksum = checksum
        self.status = ModuleStatus.ACTIVE
        self.min_secure_version = "1.0"
        self.dependencies: List[str] = []
        self.last_checked = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "name": self.name,
            "version": self.version,
            "checksum": self.checksum,
            "status": self.status.value,
            "min_secure_version": self.min_secure_version,
            "dependencies": self.dependencies,
            "last_checked": self.last_checked.isoformat()
        }


class Vulnerability:
    """Representa una vulnerabilidad detectada"""
    
    def __init__(self, module_name: str, cve_id: str, severity: SeverityLevel, description: str):
        self.module_name = module_name
        self.cve_id = cve_id
        self.severity = severity
        self.description = description
        self.detected_at = datetime.now()
    
    def to_dict(self) -> Dict[str, Any]:
        return {
            "module_name": self.module_name,
            "cve_id": self.cve_id,
            "severity": self.severity.name,
            "description": self.description,
            "detected_at": self.detected_at.isoformat()
        }


class DiagnosticEngine:
    """Motor de diagnóstico del núcleo"""
    
    def __init__(self):
        self.modules: Dict[str, Module] = {}
        self.vulnerabilities: List[Vulnerability] = []
        self.scan_history: List[Dict[str, Any]] = []
        # Base de datos de versiones seguras mínimas
        self.security_baseline = {
            "network": "2.0",
            "memory": "2.0",
            "storage": "1.5",
            "crypto": "3.1",
            "auth": "2.5"
        }
    
    def register_module(self, name: str, version: str, checksum: str = "") -> Module:
        """Registra un módulo para diagnóstico"""
        if not checksum:
            checksum = self._generate_checksum(name + version)
        module = Module(name, version, checksum)
        module.min_secure_version = self.security_baseline.get(name, "1.0")
        self.modules[name] = module
        return module
    
    def scan_modules(self) -> Dict[str, Any]:
        """Ejecuta un escaneo completo de módulos"""
        scan_result = {
            "scan_time": datetime.now().isoformat(),
            "damaged_modules": [],
            "vulnerable_modules": [],
            "deprecated_modules": [],
            "integrity_failures": [],
            "total_modules": len(self.modules),
            "healthy_modules": 0
        }
        
        for module_name, module in self.modules.items():
            module.last_checked = datetime.now()
            
            # Verificar si está dañado
            if not self._verify_integrity(module):
                module.status = ModuleStatus.DAMAGED
                scan_result["damaged_modules"].append(module_name)
                scan_result["integrity_failures"].append({
                    "module": module_name,
                    "expected_checksum": module.checksum,
                    "current_checksum": self._generate_checksum(module_name + module.version)
                })
            
            # Verificar vulnerabilidades conocidas
            if self._check_version_vulnerability(module):
                module.status = ModuleStatus.VULNERABLE
                vulnerability = Vulnerability(
                    module_name,
                    f"CVE-2026-{hash(module_name) % 10000:04d}",
                    SeverityLevel.HIGH,
                    f"Versión {module.version} es menor que la mínima segura {module.min_secure_version}"
                )
                self.vulnerabilities.append(vulnerability)
                scan_result["vulnerable_modules"].append({
                    "name": module_name,
                    "version": module.version,
                    "min_secure": module.min_secure_version
                })
            
            if module.status == ModuleStatus.ACTIVE:
                scan_result["healthy_modules"] += 1
        
        self.scan_history.append(scan_result)
        return scan_result
    
    def _verify_integrity(self, module: Module) -> bool:
        """Verifica la integridad de un módulo"""
        calculated = self._generate_checksum(module.name + module.version)
        return calculated == module.checksum or module.checksum == ""
    
    def _check_version_vulnerability(self, module: Module) -> bool:
        """Verifica si la versión tiene vulnerabilidades conocidas"""
        min_version = module.min_secure_version
        try:
            current = tuple(map(int, module.version.split(".")))
            minimum = tuple(map(int, min_version.split(".")))
            return current < minimum
        except (ValueError, AttributeError):
            return False
    
    def _generate_checksum(self, data: str) -> str:
        """Genera un checksum SHA-256"""
        return hashlib.sha256(data.encode()).hexdigest()
    
    def get_report(self) -> Dict[str, Any]:
        """Genera un reporte de diagnóstico completo"""
        if not self.scan_history:
            return {"error": "No scans performed yet"}
        
        latest_scan = self.scan_history[-1]
        return {
            "report_generated": datetime.now().isoformat(),
            "latest_scan": latest_scan,
            "total_vulnerabilities": len(self.vulnerabilities),
            "critical_issues": len(latest_scan["damaged_modules"]),
            "modules_requiring_update": len(latest_scan["vulnerable_modules"]),
            "system_health_percentage": (
                latest_scan["healthy_modules"] / latest_scan["total_modules"] * 100
                if latest_scan["total_modules"] > 0 else 0
            ),
            "recent_vulnerabilities": [
                v.to_dict() for v in self.vulnerabilities[-10:]
            ]
        }


if __name__ == "__main__":
    # Ejemplo de uso
    diagnostic = DiagnosticEngine()
    
    # Registrar módulos
    diagnostic.register_module("network", "1.2")
    diagnostic.register_module("memory", "0.9")
    diagnostic.register_module("storage", "1.5")
    diagnostic.register_module("crypto", "3.1")
    
    print("=== Ejecutando diagnóstico ===")
    scan_result = diagnostic.scan_modules()
    
    print(f"\nMódulos dañados: {len(scan_result['damaged_modules'])}")
    print(f"Módulos vulnerables: {len(scan_result['vulnerable_modules'])}")
    print(f"Módulos saludables: {scan_result['healthy_modules']}/{scan_result['total_modules']}")
    
    print("\n=== Reporte de diagnóstico ===")
    report = diagnostic.get_report()
    print(f"Salud del sistema: {report['system_health_percentage']:.1f}%")
    print(f"Vulnerabilidades detectadas: {report['total_vulnerabilities']}")
