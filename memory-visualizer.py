import subprocess
import psutil
import time
import matplotlib.pyplot as plt
import sys
from dataclasses import dataclass, field
from typing import List, Optional

SAMPLING_INTERVAL = 0.05
BYTES_TO_MB = 1024 * 1024
COLORS = {
    'rss': '#1f77b4',
    'vms': '#ff7f0e',
    'cpu': '#d62728',
    'threads': '#2ca02c'
}

@dataclass
class ProcessMetrics:
    times: List[float] = field(default_factory=list)
    rss_memory: List[float] = field(default_factory=list)
    vms_memory: List[float] = field(default_factory=list)
    cpu_usage: List[float] = field(default_factory=list)
    thread_count: List[int] = field(default_factory=list)

    def add_sample(self, time_elapsed: float, rss: float, vms: float, cpu: float, threads: int):
        self.times.append(time_elapsed)
        self.rss_memory.append(rss / BYTES_TO_MB)
        self.vms_memory.append(vms / BYTES_TO_MB)
        self.cpu_usage.append(cpu)
        self.thread_count.append(threads)

    @property
    def is_empty(self) -> bool:
        return not self.times

class ReportGenerator:
    @staticmethod
    def _clean_command_name(command: str) -> str:
        return command.replace('./', '').replace('.py', '').replace('.class', '')

    @staticmethod
    def generate(metrics: ProcessMetrics, command_original: str):
        if metrics.is_empty:
            print("⚠️ No hay datos suficientes para graficar.")
            return

        print(f"🎨 Generando gráficos...")
        name_clean = ReportGenerator._clean_command_name(command_original)
        
        fig, (ax_ram, ax_cpu, ax_threads) = plt.subplots(3, 1, figsize=(10, 12), sharex=True)
        
        ReportGenerator._set_titles(fig, metrics, name_clean)
        ReportGenerator._plot_memory(ax_ram, metrics)
        ReportGenerator._plot_cpu(ax_cpu, metrics)
        ReportGenerator._plot_threads(ax_threads, metrics)

        plt.tight_layout(rect=[0, 0, 1, 0.92])
        
        output_file = f"reporte_{name_clean}.png"
        plt.savefig(output_file)
        print(f"📊 Gráfico guardado exitosamente: {output_file}")
        plt.show()

    @staticmethod
    def _set_titles(fig, metrics: ProcessMetrics, name: str):
        max_rss = max(metrics.rss_memory)
        max_cpu = max(metrics.cpu_usage)
        max_threads = max(metrics.thread_count)
        
        fig.suptitle(f'Análisis de Rendimiento: {name}', fontsize=16)
        fig.suptitle(
            f'Peak RAM: {max_rss:.1f} MB | Peak CPU: {max_cpu:.1f}% | Peak Threads: {max_threads}', 
            fontsize=12, y=0.95
        )

    @staticmethod
    def _plot_memory(ax, metrics: ProcessMetrics):
        ax.plot(metrics.times, metrics.rss_memory, label='RAM Física (RSS)', color=COLORS['rss'], linewidth=2)
        ax.plot(metrics.times, metrics.vms_memory, label='Virtual (VMS)', color=COLORS['vms'], linestyle='--', alpha=0.7)
        ax.fill_between(metrics.times, metrics.rss_memory, color=COLORS['rss'], alpha=0.1)
        ax.set_ylabel('Memoria (MB)', fontweight='bold')
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)

    @staticmethod
    def _plot_cpu(ax, metrics: ProcessMetrics):
        ax.plot(metrics.times, metrics.cpu_usage, label='Uso CPU (%)', color=COLORS['cpu'], linewidth=1.5)
        ax.set_ylabel('CPU (%)', fontweight='bold')
        ax.set_ylim(bottom=0)
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)

    @staticmethod
    def _plot_threads(ax, metrics: ProcessMetrics):
        ax.plot(metrics.times, metrics.thread_count, label='Hilos Activos', color=COLORS['threads'], linewidth=2)
        ax.set_ylabel('Nº Hilos', fontweight='bold')
        ax.set_xlabel('Tiempo de ejecución (segundos)', fontsize=12)
        ax.legend(loc='upper right')
        ax.grid(True, alpha=0.3)

class ProcessMonitor:
    def __init__(self, command: str):
        self.command = command
        self.metrics = ProcessMetrics()

    def run(self):
        print(f"🚀 Iniciando proceso: {self.command}")
        args = self.command.split()

        try:
            process = subprocess.Popen(args)
            self._monitor_loop(process)
        except Exception as e:
            print(f"❌ Error crítico al lanzar el proceso: {e}")
        except KeyboardInterrupt:
            print("\n🛑 Monitor interrumpido por el usuario.")
            if 'process' in locals():
                process.terminate()
        finally:
            self._finalize()

    def _monitor_loop(self, process: subprocess.Popen):
        spy = psutil.Process(process.pid)
        spy.cpu_percent(interval=None)
        
        start_time = time.time()

        while process.poll() is None:
            try:
                mem_info = spy.memory_info()
                cpu_val = spy.cpu_percent(interval=None)
                threads_val = spy.num_threads()
                elapsed_time = time.time() - start_time

                self.metrics.add_sample(
                    time_elapsed=elapsed_time,
                    rss=mem_info.rss,
                    vms=mem_info.vms,
                    cpu=cpu_val,
                    threads=threads_val
                )

                time.sleep(SAMPLING_INTERVAL)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                break
    
    def _finalize(self):
        print("✅ Proceso finalizado. Delegando reporte...")
        ReportGenerator.generate(self.metrics, self.command)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 monitor_clean.py <comando>")
    else:
        cmd_input = " ".join(sys.argv[1:])
        monitor = ProcessMonitor(cmd_input)
        monitor.run()
