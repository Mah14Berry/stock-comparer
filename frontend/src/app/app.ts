import { HttpClient } from '@angular/common/http';
import { Component, ElementRef, inject, signal, viewChild } from '@angular/core';
import Chart from 'chart.js/auto';

interface Point {
  date: string;
  close: number;
}

@Component({
  selector: 'app-root',
  templateUrl: './app.html',
})
export class App {
  private http = inject(HttpClient);
  private canvas = viewChild.required<ElementRef<HTMLCanvasElement>>('chart');
  private chart?: Chart;
  error = signal('');

  load(symbol: string) {
    this.error.set('');
    this.http.get<{ symbol: string; prices: Point[] }>('/api/prices/', { params: { symbol } }).subscribe({
      next: (data) => this.draw(data.symbol, data.prices),
      error: () => this.error.set('Could not get prices'),
    });
  }

  private draw(symbol: string, points: Point[]) {
    this.chart?.destroy();
    this.chart = new Chart(this.canvas().nativeElement, {
      type: 'line',
      data: {
        labels: points.map((point) => point.date),
        datasets: [{ label: symbol, data: points.map((point) => point.close) }],
      },
    });
  }
}