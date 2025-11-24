"""
Grain Counter GUI Application
A user-friendly interface for the grain counting system with manual correction capabilities
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import cv2
import numpy as np
from grain_counter import GrainCounter
import os
import pandas as pd
from datetime import datetime


class GrainCounterGUI:
    """GUI Application for Grain Counting with manual correction."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Grain Counter - Research Application")
        self.root.geometry("1400x900")
        
        # Initialize grain counter
        self.counter = GrainCounter()
        
        # State variables
        self.current_image = None
        self.annotated_image = None
        self.display_image = None
        self.image_path = None
        self.manual_corrections = []
        self.scale_factor = 1.0
        self.results_history = []
        
        # Setup UI
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the user interface."""
        # Menu Bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open Image", command=self.load_image)
        file_menu.add_command(label="Save Result", command=self.save_result)
        file_menu.add_separator()
        file_menu.add_command(label="Export History", command=self.export_history)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        config_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Configuration", menu=config_menu)
        config_menu.add_command(label="Adjust Parameters", command=self.open_config_window)
        config_menu.add_command(label="Load Config", command=self.load_config)
        config_menu.add_command(label="Save Config", command=self.save_config)
        
        # Main container
        main_container = ttk.Frame(self.root, padding="10")
        main_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_container.columnconfigure(1, weight=1)
        main_container.rowconfigure(0, weight=1)
        
        # Left panel - Controls
        self.setup_control_panel(main_container)
        
        # Right panel - Image display
        self.setup_image_panel(main_container)
        
        # Bottom panel - Results
        self.setup_results_panel(main_container)
        
    def setup_control_panel(self, parent):
        """Setup the control panel."""
        control_frame = ttk.LabelFrame(parent, text="Controls", padding="10")
        control_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Load Image Button
        ttk.Button(
            control_frame, text="Load Image", 
            command=self.load_image, width=20
        ).grid(row=0, column=0, pady=5, sticky=tk.W+tk.E)
        
        # Count Button
        ttk.Button(
            control_frame, text="Count Grains", 
            command=self.count_grains, width=20
        ).grid(row=1, column=0, pady=5, sticky=tk.W+tk.E)
        
        # Separator
        ttk.Separator(control_frame, orient='horizontal').grid(
            row=2, column=0, sticky=(tk.W, tk.E), pady=10
        )
        
        # Manual Correction Section
        ttk.Label(control_frame, text="Manual Correction:", 
                 font=('Arial', 10, 'bold')).grid(row=3, column=0, sticky=tk.W, pady=(5, 0))
        
        correction_info = ttk.Label(
            control_frame, 
            text="Click on image:\n• Empty area: Add grain\n• Grain marker: Remove grain",
            justify=tk.LEFT,
            foreground='blue'
        )
        correction_info.grid(row=4, column=0, sticky=tk.W, pady=5)
        
        ttk.Button(
            control_frame, text="Reset Corrections", 
            command=self.reset_corrections, width=20
        ).grid(row=5, column=0, pady=5, sticky=tk.W+tk.E)
        
        # Separator
        ttk.Separator(control_frame, orient='horizontal').grid(
            row=6, column=0, sticky=(tk.W, tk.E), pady=10
        )
        
        # Current Count Display
        ttk.Label(control_frame, text="Current Count:", 
                 font=('Arial', 10, 'bold')).grid(row=7, column=0, sticky=tk.W)
        
        self.count_label = ttk.Label(
            control_frame, text="0", 
            font=('Arial', 24, 'bold'), foreground='green'
        )
        self.count_label.grid(row=8, column=0, pady=10)
        
        # Corrections Display
        self.corrections_label = ttk.Label(
            control_frame, text="Manual: +0 / -0", 
            font=('Arial', 9), foreground='blue'
        )
        self.corrections_label.grid(row=9, column=0)
        
        # Separator
        ttk.Separator(control_frame, orient='horizontal').grid(
            row=10, column=0, sticky=(tk.W, tk.E), pady=10
        )
        
        # Quick Actions
        ttk.Label(control_frame, text="Quick Actions:", 
                 font=('Arial', 10, 'bold')).grid(row=11, column=0, sticky=tk.W)
        
        ttk.Button(
            control_frame, text="Save Result Image", 
            command=self.save_result, width=20
        ).grid(row=12, column=0, pady=5, sticky=tk.W+tk.E)
        
        ttk.Button(
            control_frame, text="Copy to History", 
            command=self.add_to_history, width=20
        ).grid(row=13, column=0, pady=5, sticky=tk.W+tk.E)
        
    def setup_image_panel(self, parent):
        """Setup the image display panel."""
        image_frame = ttk.LabelFrame(parent, text="Image View", padding="10")
        image_frame.grid(row=0, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        image_frame.columnconfigure(0, weight=1)
        image_frame.rowconfigure(0, weight=1)
        
        # Canvas with scrollbars
        canvas_frame = ttk.Frame(image_frame)
        canvas_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        canvas_frame.columnconfigure(0, weight=1)
        canvas_frame.rowconfigure(0, weight=1)
        
        # Create canvas
        self.canvas = tk.Canvas(canvas_frame, bg='gray20', cursor='crosshair')
        self.canvas.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Scrollbars
        v_scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.HORIZONTAL, command=self.canvas.xview)
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        self.canvas.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Bind click event for manual correction
        self.canvas.bind('<Button-1>', self.on_canvas_click)
        
        # Zoom controls
        zoom_frame = ttk.Frame(image_frame)
        zoom_frame.grid(row=1, column=0, pady=(5, 0))
        
        ttk.Button(zoom_frame, text="Zoom In", command=lambda: self.zoom(1.2)).pack(side=tk.LEFT, padx=2)
        ttk.Button(zoom_frame, text="Zoom Out", command=lambda: self.zoom(0.8)).pack(side=tk.LEFT, padx=2)
        ttk.Button(zoom_frame, text="Fit", command=self.fit_to_window).pack(side=tk.LEFT, padx=2)
        
    def setup_results_panel(self, parent):
        """Setup the results/statistics panel."""
        results_frame = ttk.LabelFrame(parent, text="Statistics & Results", padding="10")
        results_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Create text widget for statistics
        self.stats_text = tk.Text(results_frame, height=6, wrap=tk.WORD, font=('Courier', 9))
        self.stats_text.grid(row=0, column=0, sticky=(tk.W, tk.E))
        
        # Scrollbar for text
        stats_scrollbar = ttk.Scrollbar(results_frame, orient=tk.VERTICAL, command=self.stats_text.yview)
        stats_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.stats_text.configure(yscrollcommand=stats_scrollbar.set)
        
        results_frame.columnconfigure(0, weight=1)
        
    def load_image(self):
        """Load an image file."""
        filepath = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff"),
                ("All files", "*.*")
            ]
        )
        
        if filepath:
            self.image_path = filepath
            self.current_image = cv2.imread(filepath)
            
            if self.current_image is None:
                messagebox.showerror("Error", "Could not load image")
                return
            
            # Reset state
            self.manual_corrections = []
            self.annotated_image = None
            
            # Display image
            self.display_cv_image(self.current_image)
            self.update_stats("Image loaded. Click 'Count Grains' to analyze.")
            
    def count_grains(self):
        """Count grains in the current image."""
        if self.current_image is None:
            messagebox.showwarning("Warning", "Please load an image first")
            return
        
        try:
            # Count grains
            count, output, stats = self.counter.count_grains_from_array(self.current_image)
            
            # Store result
            self.annotated_image = output
            self.manual_corrections = []
            
            # Display
            self.display_cv_image(output)
            self.update_count_display(count)
            self.display_statistics(stats)
            
        except Exception as e:
            messagebox.showerror("Error", f"Counting failed: {str(e)}")
            
    def on_canvas_click(self, event):
        """Handle clicks on the canvas for manual correction."""
        if self.annotated_image is None:
            return
        
        # Get canvas coordinates
        canvas_x = self.canvas.canvasx(event.x)
        canvas_y = self.canvas.canvasy(event.y)
        
        # Convert to image coordinates
        img_x = int(canvas_x / self.scale_factor)
        img_y = int(canvas_y / self.scale_factor)
        
        # Check if click is within image bounds
        h, w = self.annotated_image.shape[:2]
        if not (0 <= img_x < w and 0 <= img_y < h):
            return
        
        # Determine if adding or removing
        is_removal = self.is_near_grain(img_x, img_y)
        
        if is_removal:
            self.manual_corrections.append(('remove', img_x, img_y))
        else:
            self.manual_corrections.append(('add', img_x, img_y))
        
        # Update display
        self.update_manual_corrections()
        
    def is_near_grain(self, x, y, threshold=15):
        """Check if click is near an existing grain marker."""
        for contour in self.counter.grain_contours:
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cX = int(M["m10"] / M["m00"])
                cY = int(M["m01"] / M["m00"])
                
                distance = np.sqrt((x - cX)**2 + (y - cY)**2)
                if distance < threshold:
                    return True
        return False
    
    def update_manual_corrections(self):
        """Update the display with manual corrections."""
        if self.annotated_image is None:
            return
        
        # Create a fresh copy
        output = self.annotated_image.copy()
        
        # Apply manual corrections to display
        additions = sum(1 for c in self.manual_corrections if c[0] == 'add')
        removals = sum(1 for c in self.manual_corrections if c[0] == 'remove')
        
        for correction_type, x, y in self.manual_corrections:
            if correction_type == 'add':
                # Draw green circle for addition
                cv2.circle(output, (x, y), 5, (0, 255, 0), 2)
                cv2.circle(output, (x, y), 8, (0, 255, 0), 1)
            else:
                # Draw red X for removal
                cv2.line(output, (x-10, y-10), (x+10, y+10), (0, 0, 255), 2)
                cv2.line(output, (x-10, y+10), (x+10, y-10), (0, 0, 255), 2)
        
        # Update count
        adjusted_count = self.counter.last_count + additions - removals
        
        # Update display
        self.display_cv_image(output)
        self.update_count_display(adjusted_count)
        self.corrections_label.config(text=f"Manual: +{additions} / -{removals}")
        
    def reset_corrections(self):
        """Reset all manual corrections."""
        self.manual_corrections = []
        if self.annotated_image is not None:
            self.display_cv_image(self.annotated_image)
            self.update_count_display(self.counter.last_count)
            self.corrections_label.config(text="Manual: +0 / -0")
    
    def display_cv_image(self, cv_image):
        """Display an OpenCV image on the canvas."""
        # Convert BGR to RGB
        rgb_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Image
        pil_image = Image.fromarray(rgb_image)
        
        # Calculate scale to fit window
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width > 1 and canvas_height > 1:
            scale_w = canvas_width / pil_image.width
            scale_h = canvas_height / pil_image.height
            self.scale_factor = min(scale_w, scale_h, 1.0)  # Don't scale up
        else:
            self.scale_factor = 1.0
        
        # Resize image
        new_width = int(pil_image.width * self.scale_factor)
        new_height = int(pil_image.height * self.scale_factor)
        pil_image = pil_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Convert to PhotoImage
        self.display_image = ImageTk.PhotoImage(pil_image)
        
        # Update canvas
        self.canvas.delete("all")
        self.canvas.create_image(0, 0, anchor=tk.NW, image=self.display_image)
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        
    def zoom(self, factor):
        """Zoom the image."""
        if self.annotated_image is None:
            return
        
        self.scale_factor *= factor
        
        # Re-display with new scale
        output = self.annotated_image.copy()
        
        # Re-apply manual corrections
        for correction_type, x, y in self.manual_corrections:
            if correction_type == 'add':
                cv2.circle(output, (x, y), 5, (0, 255, 0), 2)
                cv2.circle(output, (x, y), 8, (0, 255, 0), 1)
            else:
                cv2.line(output, (x-10, y-10), (x+10, y+10), (0, 0, 255), 2)
                cv2.line(output, (x-10, y+10), (x+10, y-10), (0, 0, 255), 2)
        
        self.display_cv_image(output)
        
    def fit_to_window(self):
        """Fit image to window."""
        if self.annotated_image is not None:
            self.display_cv_image(self.annotated_image)
            self.update_manual_corrections()
    
    def update_count_display(self, count):
        """Update the count label."""
        self.count_label.config(text=str(count))
        
    def update_stats(self, message):
        """Update statistics display."""
        self.stats_text.delete(1.0, tk.END)
        self.stats_text.insert(tk.END, message)
        
    def display_statistics(self, stats):
        """Display detailed statistics."""
        text = f"""
Grain Counting Results - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*70}
Total Count: {stats['count']}
Average Grain Area: {stats['average_area']:.2f} pixels
Total Grain Area: {stats['total_area']:.2f} pixels
Min Area: {stats['min_area']:.2f} pixels
Max Area: {stats['max_area']:.2f} pixels
Standard Deviation: {stats['std_area']:.2f} pixels
{'='*70}
Image: {os.path.basename(self.image_path) if self.image_path else 'N/A'}
"""
        self.update_stats(text)
        
    def save_result(self):
        """Save the annotated result image."""
        if self.annotated_image is None:
            messagebox.showwarning("Warning", "No result to save")
            return
        
        filepath = filedialog.asksaveasfilename(
            title="Save Result Image",
            defaultextension=".jpg",
            filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png"), ("All files", "*.*")]
        )
        
        if filepath:
            # Get the current display with manual corrections
            output = self.annotated_image.copy()
            for correction_type, x, y in self.manual_corrections:
                if correction_type == 'add':
                    cv2.circle(output, (x, y), 5, (0, 255, 0), 2)
                else:
                    cv2.line(output, (x-10, y-10), (x+10, y+10), (0, 0, 255), 2)
                    cv2.line(output, (x-10, y+10), (x+10, y-10), (0, 0, 255), 2)
            
            cv2.imwrite(filepath, output)
            messagebox.showinfo("Success", f"Image saved to:\n{filepath}")
            
    def add_to_history(self):
        """Add current result to history."""
        if self.counter.last_count == 0:
            messagebox.showwarning("Warning", "No result to save")
            return
        
        additions = sum(1 for c in self.manual_corrections if c[0] == 'add')
        removals = sum(1 for c in self.manual_corrections if c[0] == 'remove')
        final_count = self.counter.last_count + additions - removals
        
        result = {
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'image': os.path.basename(self.image_path) if self.image_path else 'Unknown',
            'auto_count': self.counter.last_count,
            'manual_additions': additions,
            'manual_removals': removals,
            'final_count': final_count,
        }
        
        self.results_history.append(result)
        messagebox.showinfo("Success", "Result added to history")
        
    def export_history(self):
        """Export results history to CSV."""
        if not self.results_history:
            messagebox.showwarning("Warning", "No results in history")
            return
        
        filepath = filedialog.asksaveasfilename(
            title="Export History",
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv"), ("All files", "*.*")]
        )
        
        if filepath:
            df = pd.DataFrame(self.results_history)
            df.to_csv(filepath, index=False)
            messagebox.showinfo("Success", f"History exported to:\n{filepath}")
            
    def open_config_window(self):
        """Open configuration adjustment window."""
        config_window = tk.Toplevel(self.root)
        config_window.title("Adjust Parameters")
        config_window.geometry("400x500")
        
        ttk.Label(config_window, text="Processing Parameters", 
                 font=('Arial', 12, 'bold')).pack(pady=10)
        
        # Create parameter controls
        params_frame = ttk.Frame(config_window, padding="20")
        params_frame.pack(fill=tk.BOTH, expand=True)
        
        self.param_vars = {}
        
        params = [
            ('Blur Kernel Size', 'blur_kernel_size', 1, 15, 2),
            ('Morph Kernel Size', 'morph_kernel_size', 1, 10, 1),
            ('Morph Iterations', 'morph_iterations', 1, 5, 1),
            ('Dilation Iterations', 'dilation_iterations', 1, 10, 1),
            ('Distance Threshold', 'distance_threshold', 0.1, 1.0, 0.05),
            ('Min Grain Area', 'min_grain_area', 5, 200, 5),
            ('Max Grain Area', 'max_grain_area', 100, 10000, 100),
        ]
        
        for i, (label, key, min_val, max_val, resolution) in enumerate(params):
            ttk.Label(params_frame, text=label).grid(row=i, column=0, sticky=tk.W, pady=5)
            
            var = tk.DoubleVar()
            
            # Get current value
            if 'kernel' in key:
                if key == 'blur_kernel_size':
                    var.set(self.counter.config['blur_kernel'][0])
                else:
                    var.set(self.counter.config['morph_kernel'][0])
            else:
                var.set(self.counter.config[key.replace('_size', '')])
            
            self.param_vars[key] = var
            
            scale = ttk.Scale(
                params_frame, from_=min_val, to=max_val, 
                variable=var, orient=tk.HORIZONTAL
            )
            scale.grid(row=i, column=1, sticky=(tk.W, tk.E), padx=5, pady=5)
            
            value_label = ttk.Label(params_frame, textvariable=var)
            value_label.grid(row=i, column=2, padx=5)
        
        params_frame.columnconfigure(1, weight=1)
        
        # Buttons
        button_frame = ttk.Frame(config_window)
        button_frame.pack(pady=10)
        
        ttk.Button(
            button_frame, text="Apply", 
            command=lambda: self.apply_config(config_window)
        ).pack(side=tk.LEFT, padx=5)
        
        ttk.Button(
            button_frame, text="Cancel", 
            command=config_window.destroy
        ).pack(side=tk.LEFT, padx=5)
        
    def apply_config(self, window):
        """Apply configuration changes."""
        # Update config
        blur_size = int(self.param_vars['blur_kernel_size'].get())
        morph_size = int(self.param_vars['morph_kernel_size'].get())
        
        # Ensure odd kernel sizes
        if blur_size % 2 == 0:
            blur_size += 1
        if morph_size % 2 == 0:
            morph_size += 1
        
        self.counter.config['blur_kernel'] = (blur_size, blur_size)
        self.counter.config['morph_kernel'] = (morph_size, morph_size)
        self.counter.config['morph_iterations'] = int(self.param_vars['morph_iterations'].get())
        self.counter.config['dilation_iterations'] = int(self.param_vars['dilation_iterations'].get())
        self.counter.config['distance_threshold'] = self.param_vars['distance_threshold'].get()
        self.counter.config['min_grain_area'] = int(self.param_vars['min_grain_area'].get())
        self.counter.config['max_grain_area'] = int(self.param_vars['max_grain_area'].get())
        
        window.destroy()
        messagebox.showinfo("Success", "Configuration updated. Re-count to see changes.")
        
    def load_config(self):
        """Load configuration from file."""
        filepath = filedialog.askopenfilename(
            title="Load Configuration",
            filetypes=[("JSON", "*.json"), ("All files", "*.*")]
        )
        
        if filepath:
            try:
                self.counter.load_config(filepath)
                messagebox.showinfo("Success", "Configuration loaded")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load config: {str(e)}")
                
    def save_config(self):
        """Save configuration to file."""
        filepath = filedialog.asksaveasfilename(
            title="Save Configuration",
            defaultextension=".json",
            filetypes=[("JSON", "*.json"), ("All files", "*.*")]
        )
        
        if filepath:
            try:
                self.counter.save_config(filepath)
                messagebox.showinfo("Success", "Configuration saved")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save config: {str(e)}")


def main():
    """Main entry point for the GUI application."""
    root = tk.Tk()
    app = GrainCounterGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()

