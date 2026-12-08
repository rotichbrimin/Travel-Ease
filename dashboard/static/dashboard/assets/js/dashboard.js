/* 
========================================================================
   BOOTSTRAP 5 ADMIN TEMPLATE - SPARK ADMIN
   DASHBOARD CORE JAVASCRIPT MODULE
   Developed with premium UI/UX standards

   Template Name: Spark Admin
   Version: 1.0 
   Author: Spark Admin Team 
   Email: hello.sparkadmin@gmail.com
   URL: https://sparkadmin.web.id
========================================================================
*/
// console.log("Dashboard JavaScript loaded");

document.addEventListener("DOMContentLoaded", function () {
  // -----------------------------------------------------------------
  // 1. Mobile Sidebar Toggle & Backdrop Overlay
  // -----------------------------------------------------------------
  const sidebar = document.querySelector(".sidebar-wrapper");
  const toggleBtn = document.querySelector(".sidebar-toggle-btn");

  // Create and append backdrop overlay for mobile sidebar
  let overlay = document.createElement("div");
  overlay.className = "sidebar-overlay";
  document.body.appendChild(overlay);

  if (toggleBtn && sidebar) {
    toggleBtn.addEventListener("click", function (e) {
      e.stopPropagation();
      sidebar.classList.toggle("show");
      overlay.classList.toggle("show", sidebar.classList.contains("show"));
    });

    // Close sidebar when clicking on backdrop overlay
    overlay.addEventListener("click", function () {
      sidebar.classList.remove("show");
      overlay.classList.remove("show");
    });
  }

  // -----------------------------------------------------------------
  // 2. Revenue Chart (Vertical Bar Chart - Income vs Expenses)
  // -----------------------------------------------------------------
  const revenueChartEl = document.querySelector("#revenue-chart");
  if (revenueChartEl) {
    const revenueChartOptions = {
      series: [
        {
          name: "Income",
          data: [44, 55, 41, 67, 52, 70, 61, 85],
        },
        {
          name: "Expenses",
          data: [23, 33, 30, 48, 34, 45, 40, 45],
        },
      ],
      chart: {
        type: "bar",
        height: 220,
        stacked: false,
        toolbar: {
          show: false,
        },
        zoom: {
          enabled: false,
        },
        fontFamily: "Plus Jakarta Sans, sans-serif",
      },
      colors: ["#072F1F", "#B4F105"], // Dark Green (Income), Lime Green (Expenses)
      states: {
        hover: {
          filter: {
            type: "none",
          },
        },
      },
      plotOptions: {
        bar: {
          horizontal: false,
          columnWidth: "48%",
          borderRadius: 0,
        },
      },
      dataLabels: {
        enabled: false,
      },
      stroke: {
        show: true,
        width: 2,
        colors: ["transparent"],
      },
      legend: {
        show: false, // Custom legends are drawn statically in HTML to match reference layout
      },
      grid: {
        borderColor: "#E9EFEF",
        strokeDashArray: 4,
        yaxis: {
          lines: {
            show: true,
          },
        },
        xaxis: {
          lines: {
            show: false,
          },
        },
        padding: {
          top: 0,
          right: 0,
          bottom: 0,
          left: 0,
        },
      },
      xaxis: {
        categories: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
        labels: {
          style: {
            colors: "#6C7E75",
            fontSize: "11px",
            fontWeight: 500,
          },
        },
        axisBorder: {
          show: false,
        },
        axisTicks: {
          show: false,
        },
      },
      yaxis: {
        labels: {
          show: false, // Hides absolute numbers to match simplified reference chart style
        },
      },
      fill: {
        opacity: 1,
      },
      tooltip: {
        y: {
          formatter: function (val) {
            return "$ " + val + ".000";
          },
        },
        theme: "dark",
      },
    };

    const revenueChart = new ApexCharts(revenueChartEl, revenueChartOptions);
    revenueChart.render();
  }
  // -----------------------------------------------------------------
  // 3. Booking Status Overview (Donut Chart)
  // -----------------------------------------------------------------

  const bookingStatusChartEl = document.querySelector("#bookingStatusChart");

  if (bookingStatusChartEl) {
    const confirmed = Number(bookingStatusChartEl.dataset.confirmed);
    const pending = Number(bookingStatusChartEl.dataset.pending);
    const cancelled = Number(bookingStatusChartEl.dataset.cancelled);

    const bookingStatusChartOptions = {
      series: [confirmed, pending, cancelled],

      chart: {
        type: "donut",
        height: 300,
        fontFamily: "Plus Jakarta Sans, sans-serif",
      },

      labels: ["Confirmed", "Pending", "Cancelled"],

      colors: ["#22C55E", "#F97316", "#EF4444"],

      legend: {
        position: "bottom",
      },

      dataLabels: {
        enabled: true,
      },

      tooltip: {
        theme: "dark",
      },
    };

    const bookingStatusChart = new ApexCharts(
      bookingStatusChartEl,
      bookingStatusChartOptions,
    );

    bookingStatusChart.render();
  }

  const paymentStatusChartEl = document.querySelector("#paymentStatusChart");

  if (paymentStatusChartEl) {
    const confirmed = Number(paymentStatusChartEl.dataset.confirmed);
    const pending = Number(paymentStatusChartEl.dataset.pending);
    const cancelled = Number(paymentStatusChartEl.dataset.cancelled);

    console.log("Payment chart values:", {
    confirmed: confirmed,
    pending: pending,
    cancelled: cancelled
    });

    const paymentStatusChartOptions = {
      series: [confirmed, pending, cancelled],

      chart: {
        type: "donut",
        height: 300,
        fontFamily: "Plus Jakarta Sans, sans-serif",
      },

      labels: ["Confirmed", "Pending", "Cancelled"],

      colors: ["#22C55E", "#F97316", "#EF4444"],

      legend: {
        position: "bottom",
      },

      dataLabels: {
        enabled: true,
      },

      tooltip: {
        theme: "dark",
      },
    };

    const paymentStatusChart = new ApexCharts(
      paymentStatusChartEl,
      paymentStatusChartOptions,
    );

    paymentStatusChart.render();
  }

// -----------------------------------------------------------------
// 4. Monthly Bookings Chart (Bar Chart)
// -----------------------------------------------------------------

const monthlyBookingsChartEl = document.querySelector('#monthlyBookingsChart');

if (monthlyBookingsChartEl) {

    const monthlyLabels = JSON.parse(
        document.getElementById('monthly-booking-labels').textContent
    );

    const monthlyTotals = JSON.parse(
        document.getElementById('monthly-booking-totals').textContent
    );

    const monthlyBookingsOptions = {
        series: [{
            name: 'Bookings',
            data: monthlyTotals
        }],

        chart: {
            type: 'bar',
            height: 300,
            toolbar: {
                show: false
            },
            fontFamily: 'Plus Jakarta Sans, sans-serif'
        },

        plotOptions: {
            bar: {
                horizontal: false,
                columnWidth: '45%',
                borderRadius: 4
            }
        },

        dataLabels: {
            enabled: true
        },

        xaxis: {
            categories: monthlyLabels
        },

        colors: ['#0097B2'],

        yaxis: {
            min: 0,
            forceNiceScale: true
        },

        tooltip: {
            theme: 'dark'
        }
    };

    const monthlyBookingsChart = new ApexCharts(
        monthlyBookingsChartEl,
        monthlyBookingsOptions
    );

    monthlyBookingsChart.render();
}

   // -----------------------------------------------------------------
// 5. Monthly Revenue Chart (Line Chart)
// -----------------------------------------------------------------

const monthlyRevenueChartEl = document.querySelector('#monthlyRevenueChart');

if (monthlyRevenueChartEl) {

    const revenueLabels = JSON.parse(
        document.getElementById('monthly-revenue-labels').textContent
    );

    const revenueTotals = JSON.parse(
        document.getElementById('monthly-revenue-totals').textContent
    );

    const monthlyRevenueOptions = {
        series: [{
            name: 'Revenue',
            data: revenueTotals
        }],

        chart: {
            type: 'line',
            height: 300,
            toolbar: {
                show: false
            },
            fontFamily: 'Plus Jakarta Sans, sans-serif'
        },

        stroke: {
            curve: 'smooth',
            width: 3
        },

        markers: {
            size: 5
        },

        xaxis: {
            categories: revenueLabels
        },

        yaxis: {
            labels: {
                formatter: function (value) {
                    return 'KSh ' + value.toLocaleString();
                }
            }
        },

        colors: ['#0097B2'],

        tooltip: {
            y: {
                formatter: function (value) {
                    return 'KSh ' + value.toLocaleString();
                }
            },
            theme: 'dark'
        }
    };

    const monthlyRevenueChart = new ApexCharts(
        monthlyRevenueChartEl,
        monthlyRevenueOptions
    );

    monthlyRevenueChart.render();
}

  // -----------------------------------------------------------------
  // 3. Total View Performance Chart (Donut Chart)
  // -----------------------------------------------------------------
  const viewsChartEl = document.querySelector("#views-chart");
  if (viewsChartEl) {
    const viewsChartOptions = {
      series: [68, 23, 16], // View Count (68%), Percentage (23%), Sales (16%)
      chart: {
        type: "donut",
        height: 250,
        fontFamily: "Plus Jakarta Sans, sans-serif",
      },
      labels: ["View Count", "Percentage", "Sales"],
      colors: ["#B4F105", "#051C12", "#F97316"], // Lime, Forest Dark, Orange
      states: {
        hover: {
          filter: {
            type: "none",
          },
        },
      },
      legend: {
        show: false, // Custom HTML legend used below the chart
      },
      dataLabels: {
        enabled: false,
      },
      plotOptions: {
        pie: {
          donut: {
            size: "72%",
            background: "transparent",
            labels: {
              show: true,
              name: {
                show: true,
                fontSize: "12px",
                fontWeight: 500,
                color: "#6C7E75",
                offsetY: -8,
              },
              value: {
                show: true,
                fontSize: "26px",
                fontWeight: 800,
                color: "#0B130F",
                offsetY: 8,
                formatter: function (val) {
                  return val + "%";
                },
              },
              total: {
                show: true,
                label: "Total Count",
                fontSize: "11px",
                fontWeight: 500,
                color: "#6C7E75",
                formatter: function (w) {
                  return "565K";
                },
              },
            },
          },
        },
      },
      tooltip: {
        theme: "dark",
      },
    };

    const viewsChart = new ApexCharts(viewsChartEl, viewsChartOptions);
    viewsChart.render();
  }

  // -----------------------------------------------------------------
  // 4. Sparkline Charts (Net Income & Total Return)
  // -----------------------------------------------------------------
  const incomeSparkOptions = {
    series: [
      {
        name: "Net Income",
        data: [45, 51, 46, 58, 50, 62, 55, 72, 65, 79, 70, 85],
      },
    ],
    chart: {
      type: "area",
      height: 45,
      sparkline: {
        enabled: true,
      },
      fontFamily: "Plus Jakarta Sans, sans-serif",
    },
    stroke: {
      curve: "smooth",
      width: 2,
    },
    fill: {
      opacity: 0.1,
      type: "solid",
    },
    colors: ["#22C55E"], // Green color matching trend-up
    tooltip: {
      fixed: {
        enabled: false,
      },
      x: {
        show: false,
      },
      y: {
        title: {
          formatter: function (seriesName) {
            return "";
          },
        },
      },
      marker: {
        show: false,
      },
    },
  };

  const returnSparkOptions = {
    series: [
      {
        name: "Total Return",
        data: [50, 48, 55, 45, 40, 38, 42, 35, 30, 28, 32, 24],
      },
    ],
    chart: {
      type: "area",
      height: 45,
      sparkline: {
        enabled: true,
      },
      fontFamily: "Plus Jakarta Sans, sans-serif",
    },
    stroke: {
      curve: "smooth",
      width: 2,
    },
    fill: {
      opacity: 0.1,
      type: "solid",
    },
    colors: ["#EF4444"], // Red color matching trend-down
    tooltip: {
      fixed: {
        enabled: false,
      },
      x: {
        show: false,
      },
      y: {
        title: {
          formatter: function (seriesName) {
            return "";
          },
        },
      },
      marker: {
        show: false,
      },
    },
  };

  const incomeSparkEl = document.querySelector("#income-sparkline");
  if (incomeSparkEl) {
    const incomeSpark = new ApexCharts(incomeSparkEl, incomeSparkOptions);
    incomeSpark.render();
  }

  const returnSparkEl = document.querySelector("#return-sparkline");
  if (returnSparkEl) {
    const returnSpark = new ApexCharts(returnSparkEl, returnSparkOptions);
    returnSpark.render();
  }

  // -----------------------------------------------------------------
  // 5. Flatpickr Date Range Picker Initialization
  // -----------------------------------------------------------------
  const datePickerTrigger = document.querySelector("#date-picker-trigger");
  const selectedRangeText = document.querySelector("#selected-date-range");

  if (datePickerTrigger && selectedRangeText) {
    flatpickr(datePickerTrigger, {
      mode: "range",
      dateFormat: "Y-m-d",
      defaultDate: ["2026-01-12", "2026-01-23"],
      onValueUpdate: function (selectedDates, dateStr, instance) {
        if (selectedDates.length === 2) {
          const startStr = instance.formatDate(selectedDates[0], "F j, Y");
          const endStr = instance.formatDate(selectedDates[1], "F j, Y");
          selectedRangeText.textContent = `${startStr} - ${endStr}`;
        } else if (selectedDates.length === 1) {
          const startStr = instance.formatDate(selectedDates[0], "F j, Y");
          selectedRangeText.textContent = startStr;
        }
      },
    });
  }

  // -----------------------------------------------------------------
  // 6. Desktop Sidebar Minimize Interaction
  // -----------------------------------------------------------------
  const desktopToggleBtn = document.querySelector("#desktop-sidebar-toggle");
  if (desktopToggleBtn) {
    desktopToggleBtn.addEventListener("click", function () {
      document.body.classList.toggle("sidebar-minimized");

      // Toggle icon direction
      const icon = desktopToggleBtn.querySelector("i");
      if (icon) {
        if (document.body.classList.contains("sidebar-minimized")) {
          icon.className = "bi bi-chevron-bar-right";
        } else {
          icon.className = "bi bi-chevron-bar-left";
        }
      }

      // Trigger a window resize event so that charts (ApexCharts) redraw correctly
      setTimeout(() => {
        window.dispatchEvent(new Event("resize"));
      }, 300);
    });
  }

  // -----------------------------------------------------------------
  // 7. Fullscreen Toggle Interaction
  // -----------------------------------------------------------------
  const fullscreenBtn = document.querySelector("#btn-fullscreen");
  if (fullscreenBtn) {
    fullscreenBtn.addEventListener("click", function () {
      if (!document.fullscreenElement) {
        document.documentElement
          .requestFullscreen()
          .then(() => {
            updateFullscreenIcon(true);
          })
          .catch((err) => {
            console.error(
              `Error attempting to enable fullscreen mode: ${err.message}`,
            );
          });
      } else {
        document
          .exitFullscreen()
          .then(() => {
            updateFullscreenIcon(false);
          })
          .catch((err) => {
            console.error(
              `Error attempting to exit fullscreen mode: ${err.message}`,
            );
          });
      }
    });

    function updateFullscreenIcon(isFullscreen) {
      const icon = fullscreenBtn.querySelector("i");
      if (icon) {
        if (isFullscreen) {
          icon.className = "bi bi-fullscreen-exit";
        } else {
          icon.className = "bi bi-arrows-fullscreen";
        }
      }
    }

    // Listen for browser native fullscreen changes (e.g. Esc key)
    document.addEventListener("fullscreenchange", () => {
      if (document.fullscreenElement) {
        updateFullscreenIcon(true);
      } else {
        updateFullscreenIcon(false);
      }
    });
  }
});
