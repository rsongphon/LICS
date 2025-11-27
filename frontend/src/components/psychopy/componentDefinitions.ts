/**
 * Component Definitions - TypeScript types and registry for PsychoPy components
 *
 * This module provides:
 * - TypeScript interfaces for component metadata
 * - Component registry fetched from backend API
 * - Type-safe access to component definitions
 */

// ============================================================================
// TypeScript Types
// ============================================================================

export type ParameterType =
  | 'float'
  | 'int'
  | 'str'
  | 'color'
  | 'bool'
  | 'tuple'
  | 'list'
  | 'select'
  | 'file';

export type ParameterGroup = 'basic' | 'appearance' | 'timing' | 'advanced';

export type ComponentCategory =
  | 'visual'
  | 'input'
  | 'audio'
  | 'response'
  | 'control'
  | 'hardware';

export interface ValidationRules {
  min?: number;
  max?: number;
  minLength?: number;
  maxLength?: number;
  options?: string[];
  pattern?: string;
}

export interface ComponentParameter {
  name: string;
  type: ParameterType;
  default: unknown;
  description: string;
  group: ParameterGroup;
  validation?: ValidationRules;
  required?: boolean;
}

export interface ComponentDefinition {
  type: string;
  category: ComponentCategory;
  parameters: ComponentParameter[];
  parameterGroups: Record<ParameterGroup, ComponentParameter[]>;
}

// ============================================================================
// Component Registry
// ============================================================================

/**
 * Component registry - will be populated from backend API
 */
class ComponentRegistry {
  private components: Map<string, ComponentDefinition> = new Map();
  private initialized = false;

  /**
   * Initialize registry by fetching component definitions from backend
   */
  async initialize(): Promise<void> {
    if (this.initialized) return;

    try {
      // TODO: Replace with actual API endpoint when backend route is created
      // For now, we'll register components manually

      // Register Rect component (matches backend RectComponent)
      const rectParameters: ComponentParameter[] = [
          // Basic group
          {
            name: 'width',
            type: 'float',
            default: 0.5,
            description: 'Width of the rectangle in stimulus units',
            group: 'basic',
            required: true,
          },
          {
            name: 'height',
            type: 'float',
            default: 0.5,
            description: 'Height of the rectangle in stimulus units',
            group: 'basic',
            required: true,
          },
          {
            name: 'pos',
            type: 'tuple',
            default: [0.0, 0.0],
            description: 'Position (x, y) of the rectangle center',
            group: 'basic',
            required: true,
          },
          {
            name: 'fillColor',
            type: 'color',
            default: 'white',
            description: 'Fill color (name, hex, or RGB tuple)',
            group: 'basic',
            required: true,
          },

          // Appearance group
          {
            name: 'lineColor',
            type: 'color',
            default: 'white',
            description: 'Border/outline color',
            group: 'appearance',
            required: true,
          },
          {
            name: 'lineWidth',
            type: 'float',
            default: 1.5,
            description: 'Border width in pixels',
            group: 'appearance',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'opacity',
            type: 'float',
            default: 1.0,
            description: 'Transparency (0.0=transparent, 1.0=opaque)',
            group: 'appearance',
            validation: { min: 0.0, max: 1.0 },
            required: true,
          },
          {
            name: 'ori',
            type: 'float',
            default: 0.0,
            description: 'Orientation/rotation in degrees (clockwise)',
            group: 'appearance',
            required: true,
          },
          {
            name: 'colorSpace',
            type: 'select',
            default: 'rgb',
            description: 'Color space for color values',
            group: 'appearance',
            validation: {
              options: ['rgb', 'rgb255', 'hsv', 'hex', 'dkl', 'lms'],
            },
            required: true,
          },

          // Timing group
          {
            name: 'startTime',
            type: 'float',
            default: 0.0,
            description: 'Time to start displaying (seconds from trial start)',
            group: 'timing',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'duration',
            type: 'float',
            default: 1.0,
            description: 'How long to display (seconds, -1 for indefinite)',
            group: 'timing',
            validation: { min: -1 },
            required: true,
          },

          // Advanced group
          {
            name: 'units',
            type: 'select',
            default: 'norm',
            description: 'Coordinate system for position and size',
            group: 'advanced',
            validation: {
              options: ['norm', 'pix', 'height', 'deg', 'cm'],
            },
            required: true,
          },
          {
            name: 'anchor',
            type: 'select',
            default: 'center',
            description: 'Reference point for positioning',
            group: 'advanced',
            validation: {
              options: [
                'center',
                'top',
                'bottom',
                'left',
                'right',
                'top-left',
                'top-right',
                'bottom-left',
                'bottom-right',
              ],
            },
            required: true,
          },
          {
            name: 'interpolate',
            type: 'bool',
            default: true,
            description: 'Enable texture interpolation (antialiasing)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'draggable',
            type: 'bool',
            default: false,
            description: 'Allow drag-and-drop repositioning with mouse',
            group: 'advanced',
            required: true,
          },
          {
            name: 'depth',
            type: 'float',
            default: 0.0,
            description: 'Z-order for layering (lower values = behind)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'flipHoriz',
            type: 'bool',
            default: false,
            description: 'Flip horizontally (mirror on Y axis)',
            group: 'advanced',
            required: false,
          },
          {
            name: 'flipVert',
            type: 'bool',
            default: false,
            description: 'Flip vertically (mirror on X axis)',
            group: 'advanced',
            required: false,
          },
        ];

      this.registerComponent({
        type: 'rect',
        category: 'visual',
        parameters: rectParameters,
      });

      // Register Circle component (matches backend CircleComponent)
      const circleParameters: ComponentParameter[] = [
          // Basic group
          {
            name: 'radius',
            type: 'float',
            default: 0.2,
            description: 'Radius of the circle in stimulus units',
            group: 'basic',
            required: true,
          },
          {
            name: 'pos',
            type: 'tuple',
            default: [0.0, 0.0],
            description: 'Position (x, y) of the circle center',
            group: 'basic',
            required: true,
          },
          {
            name: 'fillColor',
            type: 'color',
            default: 'white',
            description: 'Fill color (name, hex, or RGB tuple)',
            group: 'basic',
            required: true,
          },

          // Appearance group
          {
            name: 'lineColor',
            type: 'color',
            default: 'white',
            description: 'Border/outline color',
            group: 'appearance',
            required: true,
          },
          {
            name: 'lineWidth',
            type: 'float',
            default: 1.5,
            description: 'Border width in pixels',
            group: 'appearance',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'opacity',
            type: 'float',
            default: 1.0,
            description: 'Transparency (0.0=transparent, 1.0=opaque)',
            group: 'appearance',
            validation: { min: 0.0, max: 1.0 },
            required: true,
          },
          {
            name: 'colorSpace',
            type: 'select',
            default: 'rgb',
            description: 'Color space for color values',
            group: 'appearance',
            validation: { options: ['rgb', 'rgb255', 'hsv', 'hex', 'dkl', 'lms'] },
            required: true,
          },

          // Timing group
          {
            name: 'startTime',
            type: 'float',
            default: 0.0,
            description: 'Time to start displaying (seconds from trial start)',
            group: 'timing',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'duration',
            type: 'float',
            default: 1.0,
            description: 'How long to display (seconds, -1 for indefinite)',
            group: 'timing',
            validation: { min: -1 },
            required: true,
          },

          // Advanced group
          {
            name: 'units',
            type: 'select',
            default: 'norm',
            description: 'Coordinate system for position and size',
            group: 'advanced',
            validation: { options: ['norm', 'pix', 'height', 'deg', 'cm'] },
            required: true,
          },
          {
            name: 'anchor',
            type: 'select',
            default: 'center',
            description: 'Reference point for positioning',
            group: 'advanced',
            validation: {
              options: [
                'center',
                'top',
                'bottom',
                'left',
                'right',
                'top-left',
                'top-right',
                'bottom-left',
                'bottom-right',
              ],
            },
            required: true,
          },
          {
            name: 'interpolate',
            type: 'bool',
            default: true,
            description: 'Enable texture interpolation (antialiasing)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'draggable',
            type: 'bool',
            default: false,
            description: 'Allow drag-and-drop repositioning with mouse',
            group: 'advanced',
            required: true,
          },
          {
            name: 'depth',
            type: 'float',
            default: 0.0,
            description: 'Z-order for layering (lower values = behind)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'edges',
            type: 'int',
            default: 100,
            description: 'Number of edges (higher = smoother circle)',
            group: 'advanced',
            validation: { min: 3 },
            required: true,
          },
        ];

      this.registerComponent({
        type: 'circle',
        category: 'visual',
        parameters: circleParameters,
      });

      // Register Polygon component (matches backend PolygonComponent)
      const polygonParameters: ComponentParameter[] = [
          // Basic group
          {
            name: 'edges',
            type: 'int',
            default: 5,
            description: 'Number of edges/vertices for regular polygon',
            group: 'basic',
            validation: { min: 3 },
            required: true,
          },
          {
            name: 'radius',
            type: 'float',
            default: 0.2,
            description: 'Radius of the polygon (size)',
            group: 'basic',
            required: true,
          },
          {
            name: 'pos',
            type: 'tuple',
            default: [0.0, 0.0],
            description: 'Position (x, y) of the polygon center',
            group: 'basic',
            required: true,
          },
          {
            name: 'fillColor',
            type: 'color',
            default: 'white',
            description: 'Fill color (name, hex, or RGB tuple)',
            group: 'basic',
            required: true,
          },

          // Appearance group
          {
            name: 'lineColor',
            type: 'color',
            default: 'white',
            description: 'Border/outline color',
            group: 'appearance',
            required: true,
          },
          {
            name: 'lineWidth',
            type: 'float',
            default: 1.5,
            description: 'Border width in pixels',
            group: 'appearance',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'opacity',
            type: 'float',
            default: 1.0,
            description: 'Transparency (0.0=transparent, 1.0=opaque)',
            group: 'appearance',
            validation: { min: 0.0, max: 1.0 },
            required: true,
          },
          {
            name: 'ori',
            type: 'float',
            default: 0.0,
            description: 'Orientation/rotation in degrees (clockwise)',
            group: 'appearance',
            required: true,
          },
          {
            name: 'colorSpace',
            type: 'select',
            default: 'rgb',
            description: 'Color space for color values',
            group: 'appearance',
            validation: { options: ['rgb', 'rgb255', 'hsv', 'hex', 'dkl', 'lms'] },
            required: true,
          },

          // Timing group
          {
            name: 'startTime',
            type: 'float',
            default: 0.0,
            description: 'Time to start displaying (seconds from trial start)',
            group: 'timing',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'duration',
            type: 'float',
            default: 1.0,
            description: 'How long to display (seconds, -1 for indefinite)',
            group: 'timing',
            validation: { min: -1 },
            required: true,
          },

          // Advanced group
          {
            name: 'units',
            type: 'select',
            default: 'norm',
            description: 'Coordinate system for position and size',
            group: 'advanced',
            validation: { options: ['norm', 'pix', 'height', 'deg', 'cm'] },
            required: true,
          },
          {
            name: 'anchor',
            type: 'select',
            default: 'center',
            description: 'Reference point for positioning',
            group: 'advanced',
            validation: {
              options: [
                'center',
                'top',
                'bottom',
                'left',
                'right',
                'top-left',
                'top-right',
                'bottom-left',
                'bottom-right',
              ],
            },
            required: true,
          },
          {
            name: 'interpolate',
            type: 'bool',
            default: true,
            description: 'Enable texture interpolation (antialiasing)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'draggable',
            type: 'bool',
            default: false,
            description: 'Allow drag-and-drop repositioning with mouse',
            group: 'advanced',
            required: true,
          },
          {
            name: 'depth',
            type: 'float',
            default: 0.0,
            description: 'Z-order for layering (lower values = behind)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'closeShape',
            type: 'bool',
            default: true,
            description: 'Whether to close the shape (connect last to first vertex)',
            group: 'advanced',
            required: true,
          },
        ];

      this.registerComponent({
        type: 'polygon',
        category: 'visual',
        parameters: polygonParameters,
      });

      // Register TextStim component (matches backend TextStimComponent)
      const textstimParameters: ComponentParameter[] = [
          // Basic group
          {
            name: 'text',
            type: 'str',
            default: 'Hello World',
            description: 'The text to display',
            group: 'basic',
            required: true,
          },
          {
            name: 'font',
            type: 'str',
            default: 'Arial',
            description: 'Font face (e.g., Arial, Times, Courier)',
            group: 'basic',
            required: true,
          },
          {
            name: 'pos',
            type: 'tuple',
            default: [0.0, 0.0],
            description: 'Position (x, y) of the text',
            group: 'basic',
            required: true,
          },
          {
            name: 'height',
            type: 'float',
            default: 0.1,
            description: 'Height of the text (size)',
            group: 'basic',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'color',
            type: 'color',
            default: 'white',
            description: 'Text color (name, hex, or RGB tuple)',
            group: 'basic',
            required: true,
          },

          // Appearance group
          {
            name: 'opacity',
            type: 'float',
            default: 1.0,
            description: 'Transparency (0.0=transparent, 1.0=opaque)',
            group: 'appearance',
            validation: { min: 0.0, max: 1.0 },
            required: true,
          },
          {
            name: 'contrast',
            type: 'float',
            default: 1.0,
            description: 'Contrast of the text stimulus',
            group: 'appearance',
            validation: { min: -1.0, max: 1.0 },
            required: true,
          },
          {
            name: 'ori',
            type: 'float',
            default: 0.0,
            description: 'Orientation/rotation in degrees (clockwise)',
            group: 'appearance',
            required: true,
          },
          {
            name: 'colorSpace',
            type: 'select',
            default: 'rgb',
            description: 'Color space for color values',
            group: 'appearance',
            validation: { options: ['rgb', 'rgb255', 'hsv', 'hex', 'dkl', 'lms'] },
            required: true,
          },
          {
            name: 'bold',
            type: 'bool',
            default: false,
            description: 'Bold text style',
            group: 'appearance',
            required: true,
          },
          {
            name: 'italic',
            type: 'bool',
            default: false,
            description: 'Italic text style',
            group: 'appearance',
            required: true,
          },

          // Timing group
          {
            name: 'startTime',
            type: 'float',
            default: 0.0,
            description: 'Time to start displaying (seconds from trial start)',
            group: 'timing',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'duration',
            type: 'float',
            default: 1.0,
            description: 'How long to display (seconds, -1 for indefinite)',
            group: 'timing',
            validation: { min: -1 },
            required: true,
          },

          // Advanced group
          {
            name: 'units',
            type: 'select',
            default: 'norm',
            description: 'Coordinate system for position and size',
            group: 'advanced',
            validation: { options: ['norm', 'pix', 'height', 'deg', 'cm'] },
            required: true,
          },
          {
            name: 'wrapWidth',
            type: 'float',
            default: 1.0,
            description: 'Width for text wrapping (in specified units)',
            group: 'advanced',
            validation: { min: 0 },
            required: false,
          },
          {
            name: 'alignText',
            type: 'select',
            default: 'center',
            description: 'Horizontal text alignment',
            group: 'advanced',
            validation: { options: ['left', 'center', 'right'] },
            required: true,
          },
          {
            name: 'anchor',
            type: 'select',
            default: 'center',
            description: 'Reference point for positioning',
            group: 'advanced',
            validation: {
              options: [
                'center',
                'top',
                'bottom',
                'left',
                'right',
                'top-left',
                'top-right',
                'bottom-left',
                'bottom-right',
                'center-left',
                'center-right',
                'top-center',
                'bottom-center',
              ],
            },
            required: true,
          },
          {
            name: 'flipHoriz',
            type: 'bool',
            default: false,
            description: 'Flip horizontally (mirror on Y axis)',
            group: 'advanced',
            required: false,
          },
          {
            name: 'flipVert',
            type: 'bool',
            default: false,
            description: 'Flip vertically (mirror on X axis)',
            group: 'advanced',
            required: false,
          },
          {
            name: 'languageStyle',
            type: 'select',
            default: 'LTR',
            description: 'Language direction',
            group: 'advanced',
            validation: { options: ['LTR', 'RTL', 'Arabic'] },
            required: true,
          },
          {
            name: 'draggable',
            type: 'bool',
            default: false,
            description: 'Allow drag-and-drop repositioning with mouse',
            group: 'advanced',
            required: true,
          },
          {
            name: 'depth',
            type: 'float',
            default: 0.0,
            description: 'Z-order for layering (lower values = behind)',
            group: 'advanced',
            required: true,
          },
        ];

      this.registerComponent({
        type: 'textstim',
        category: 'visual',
        parameters: textstimParameters,
      });

      // Register ImageStim component (matches backend ImageStimComponent)
      const imagestimParameters: ComponentParameter[] = [
          // Basic group
          {
            name: 'image',
            type: 'file',
            default: '',
            description: 'Path to image file (PNG, JPG, BMP, etc.)',
            group: 'basic',
            required: true,
          },
          {
            name: 'pos',
            type: 'tuple',
            default: [0.0, 0.0],
            description: 'Position (x, y) of the image center',
            group: 'basic',
            required: true,
          },
          {
            name: 'size',
            type: 'tuple',
            default: [0.5, 0.5],
            description: 'Size (width, height) of the image',
            group: 'basic',
            required: false,
          },
          {
            name: 'mask',
            type: 'str',
            default: '',
            description: 'Mask to apply (e.g., "circle", "gauss", or path to mask image)',
            group: 'basic',
            required: false,
          },

          // Appearance group
          {
            name: 'color',
            type: 'color',
            default: 'white',
            description: 'Color to multiply with image (for tinting)',
            group: 'appearance',
            required: true,
          },
          {
            name: 'opacity',
            type: 'float',
            default: 1.0,
            description: 'Transparency (0.0=transparent, 1.0=opaque)',
            group: 'appearance',
            validation: { min: 0.0, max: 1.0 },
            required: true,
          },
          {
            name: 'contrast',
            type: 'float',
            default: 1.0,
            description: 'Contrast of the image stimulus',
            group: 'appearance',
            validation: { min: -1.0, max: 1.0 },
            required: true,
          },
          {
            name: 'ori',
            type: 'float',
            default: 0.0,
            description: 'Orientation/rotation in degrees (clockwise)',
            group: 'appearance',
            required: true,
          },
          {
            name: 'colorSpace',
            type: 'select',
            default: 'rgb',
            description: 'Color space for color values',
            group: 'appearance',
            validation: { options: ['rgb', 'rgb255', 'hsv', 'hex', 'dkl', 'lms'] },
            required: true,
          },

          // Timing group
          {
            name: 'startTime',
            type: 'float',
            default: 0.0,
            description: 'Time to start displaying (seconds from trial start)',
            group: 'timing',
            validation: { min: 0 },
            required: true,
          },
          {
            name: 'duration',
            type: 'float',
            default: 1.0,
            description: 'How long to display (seconds, -1 for indefinite)',
            group: 'timing',
            validation: { min: -1 },
            required: true,
          },

          // Advanced group
          {
            name: 'units',
            type: 'select',
            default: 'norm',
            description: 'Coordinate system for position and size',
            group: 'advanced',
            validation: { options: ['norm', 'pix', 'height', 'deg', 'cm'] },
            required: true,
          },
          {
            name: 'anchor',
            type: 'select',
            default: 'center',
            description: 'Reference point for positioning',
            group: 'advanced',
            validation: {
              options: [
                'center',
                'top',
                'bottom',
                'left',
                'right',
                'top-left',
                'top-right',
                'bottom-left',
                'bottom-right',
                'center-left',
                'center-right',
                'top-center',
                'bottom-center',
              ],
            },
            required: true,
          },
          {
            name: 'interpolate',
            type: 'bool',
            default: true,
            description: 'Enable texture interpolation (antialiasing)',
            group: 'advanced',
            required: true,
          },
          {
            name: 'flipHoriz',
            type: 'bool',
            default: false,
            description: 'Flip horizontally (mirror on Y axis)',
            group: 'advanced',
            required: false,
          },
          {
            name: 'flipVert',
            type: 'bool',
            default: false,
            description: 'Flip vertically (mirror on X axis)',
            group: 'advanced',
            required: false,
          },
          {
            name: 'draggable',
            type: 'bool',
            default: false,
            description: 'Allow drag-and-drop repositioning with mouse',
            group: 'advanced',
            required: true,
          },
          {
            name: 'depth',
            type: 'float',
            default: 0.0,
            description: 'Z-order for layering (lower values = behind)',
            group: 'advanced',
            required: true,
          },
        ];

      this.registerComponent({
        type: 'imagestim',
        category: 'visual',
        parameters: imagestimParameters,
      });

      // ========================================================================
      // Input Components - Keyboard, Mouse
      // ========================================================================

      const keyboardParameters: ComponentParameter[] = [
        // Basic group
        {
          name: 'allowedKeys',
          type: 'str',
          default: "'space','left','right'",
          description: "Comma-separated list of allowed keys (e.g., 'space','left','right')",
          group: 'basic',
          required: true,
        },
        {
          name: 'storeResponse',
          type: 'bool',
          default: true,
          description: 'Whether to store the key press response',
          group: 'basic',
          required: true,
        },
        {
          name: 'forceEndRoutine',
          type: 'bool',
          default: true,
          description: 'End the routine when a key is pressed',
          group: 'basic',
          required: true,
        },
        {
          name: 'correctAns',
          type: 'str',
          default: '',
          description: 'The correct answer (optional, for accuracy tracking)',
          group: 'basic',
          required: false,
        },

        // Timing group
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'Time to start listening for key presses (seconds)',
          group: 'timing',
          validation: { min: 0 },
          required: true,
        },
        {
          name: 'duration',
          type: 'float',
          default: -1.0,
          description: 'How long to listen for responses (-1 for indefinite)',
          group: 'timing',
          validation: { min: -1 },
          required: true,
        },

        // Advanced group
        {
          name: 'store',
          type: 'select',
          default: 'last key',
          description: 'Which key press to store',
          group: 'advanced',
          validation: { options: ['first key', 'last key', 'all keys', 'nothing'] },
          required: true,
        },
        {
          name: 'storeCorrect',
          type: 'bool',
          default: true,
          description: 'Store whether the response was correct',
          group: 'advanced',
          required: true,
        },
        {
          name: 'syncScreenRefresh',
          type: 'bool',
          default: true,
          description: 'Sync key presses to screen refresh for precise timing',
          group: 'advanced',
          required: true,
        },
        {
          name: 'discard',
          type: 'str',
          default: "'escape'",
          description: "Keys to discard/ignore (e.g., 'escape')",
          group: 'advanced',
          required: false,
        },
        {
          name: 'deviceLabel',
          type: 'str',
          default: '',
          description: 'Label for keyboard device (optional)',
          group: 'advanced',
          required: false,
        },
        {
          name: 'waitRelease',
          type: 'bool',
          default: true,
          description: 'Wait for key release before recording next press',
          group: 'advanced',
          required: true,
        },
      ];

      this.registerComponent({
        type: 'keyboard',
        category: 'input',
        parameters: keyboardParameters,
      });

      const mouseParameters: ComponentParameter[] = [
        // Basic group
        {
          name: 'clickableStimuli',
          type: 'str',
          default: '',
          description: 'Comma-separated list of component names that can be clicked',
          group: 'basic',
          required: false,
        },
        {
          name: 'saveMouseState',
          type: 'bool',
          default: true,
          description: 'Save the mouse state (position, clicks, times)',
          group: 'basic',
          required: true,
        },
        {
          name: 'forceEndRoutine',
          type: 'bool',
          default: true,
          description: 'End the routine when a click is detected',
          group: 'basic',
          required: true,
        },
        {
          name: 'newClicksOnly',
          type: 'bool',
          default: true,
          description: 'Only register new clicks (ignore clicks from before component started)',
          group: 'basic',
          required: true,
        },

        // Timing group
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'Time to start listening for mouse clicks (seconds)',
          group: 'timing',
          validation: { min: 0 },
          required: true,
        },
        {
          name: 'duration',
          type: 'float',
          default: -1.0,
          description: 'How long to listen for clicks (-1 for indefinite)',
          group: 'timing',
          validation: { min: -1 },
          required: true,
        },

        // Advanced group
        {
          name: 'validButtons',
          type: 'str',
          default: "'left','middle','right'",
          description: 'Which mouse buttons are valid (comma-separated)',
          group: 'advanced',
          required: true,
        },
        {
          name: 'store',
          type: 'select',
          default: 'last click',
          description: 'Which click to store',
          group: 'advanced',
          validation: { options: ['first click', 'last click', 'all clicks', 'nothing'] },
          required: true,
        },
        {
          name: 'timeRelativeTo',
          type: 'select',
          default: 'mouse onset',
          description: 'What to measure reaction time relative to',
          group: 'advanced',
          validation: { options: ['mouse onset', 'experiment', 'routine'] },
          required: true,
        },
        {
          name: 'clickWhenDown',
          type: 'bool',
          default: false,
          description: 'Register click on button press (True) or release (False)',
          group: 'advanced',
          required: true,
        },
        {
          name: 'savePosition',
          type: 'bool',
          default: true,
          description: 'Save mouse position at each click',
          group: 'advanced',
          required: true,
        },
        {
          name: 'saveClicks',
          type: 'bool',
          default: true,
          description: 'Save which button was clicked',
          group: 'advanced',
          required: true,
        },
      ];

      this.registerComponent({
        type: 'mouse',
        category: 'input',
        parameters: mouseParameters,
      });

      // ============================================================
      // AUDIO COMPONENTS
      // ============================================================

      // --- Sound Component (Audio File Playback) ---
      const soundParameters: ComponentParameter[] = [
        {
          name: 'sound',
          type: 'file',
          default: '',
          description: 'Path to sound file (WAV, MP3, OGG, etc.)',
          group: 'basic',
          required: true,
        },
        {
          name: 'volume',
          type: 'float',
          default: 1.0,
          description: 'Volume (0.0 to 1.0, where 1.0 is 100%)',
          group: 'basic',
          required: true,
          validation: { min: 0.0, max: 1.0 },
        },
        {
          name: 'loops',
          type: 'int',
          default: 0,
          description: 'Number of additional loops (0 = play once, -1 = loop forever)',
          group: 'basic',
          required: true,
          validation: { min: -1 },
        },
        {
          name: 'stopWithRoutine',
          type: 'bool',
          default: true,
          description: 'Stop playback when routine ends',
          group: 'basic',
          required: true,
        },
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'Time to start playback (seconds)',
          group: 'timing',
          required: true,
        },
        {
          name: 'duration',
          type: 'float',
          default: -1.0,
          description: 'Duration to play (-1 for file duration)',
          group: 'timing',
          required: true,
        },
        {
          name: 'stereo',
          type: 'bool',
          default: true,
          description: 'Stereo playback (false for mono)',
          group: 'advanced',
          required: true,
        },
        {
          name: 'preLoad',
          type: 'bool',
          default: false,
          description: 'Pre-load sound file into memory',
          group: 'advanced',
          required: true,
        },
        {
          name: 'hamming',
          type: 'bool',
          default: true,
          description: 'Apply Hamming window to reduce clicks',
          group: 'advanced',
          required: true,
        },
        {
          name: 'sampleRate',
          type: 'int',
          default: 44100,
          description: 'Sample rate in Hz',
          group: 'advanced',
          required: true,
          validation: { min: 8000, max: 192000 },
        },
        {
          name: 'blockSize',
          type: 'int',
          default: 128,
          description: 'Audio block size (smaller = lower latency)',
          group: 'advanced',
          required: true,
          validation: { min: 16, max: 4096 },
        },
        {
          name: 'syncScreenRefresh',
          type: 'bool',
          default: false,
          description: 'Sync sound onset with screen refresh',
          group: 'advanced',
          required: true,
        },
      ];

      this.registerComponent({
        type: 'sound',
        category: 'audio',
        parameters: soundParameters,
      });

      // --- Tone Component (Pure Tone Generation) ---
      const toneParameters: ComponentParameter[] = [
        {
          name: 'frequency',
          type: 'float',
          default: 440.0,
          description: 'Frequency in Hz (440 Hz = A4 note)',
          group: 'basic',
          required: true,
          validation: { min: 20.0, max: 20000.0 },
        },
        {
          name: 'volume',
          type: 'float',
          default: 1.0,
          description: 'Volume (0.0 to 1.0, where 1.0 is 100%)',
          group: 'basic',
          required: true,
          validation: { min: 0.0, max: 1.0 },
        },
        {
          name: 'waveform',
          type: 'select',
          default: 'sine',
          description: 'Waveform type',
          group: 'basic',
          required: true,
          validation: { options: ['sine', 'square', 'sawtooth', 'triangle'] },
        },
        {
          name: 'stopWithRoutine',
          type: 'bool',
          default: true,
          description: 'Stop tone when routine ends',
          group: 'basic',
          required: true,
        },
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'Time to start tone (seconds)',
          group: 'timing',
          required: true,
        },
        {
          name: 'duration',
          type: 'float',
          default: 0.5,
          description: 'Duration of tone (seconds)',
          group: 'timing',
          required: true,
          validation: { min: 0.001 },
        },
        {
          name: 'sampleRate',
          type: 'int',
          default: 44100,
          description: 'Sample rate in Hz',
          group: 'advanced',
          required: true,
          validation: { min: 8000, max: 192000 },
        },
        {
          name: 'blockSize',
          type: 'int',
          default: 128,
          description: 'Audio block size (smaller = lower latency)',
          group: 'advanced',
          required: true,
          validation: { min: 16, max: 4096 },
        },
        {
          name: 'hamming',
          type: 'bool',
          default: true,
          description: 'Apply Hamming window to reduce clicks',
          group: 'advanced',
          required: true,
        },
        {
          name: 'stereo',
          type: 'bool',
          default: true,
          description: 'Stereo output (false for mono)',
          group: 'advanced',
          required: true,
        },
        {
          name: 'syncScreenRefresh',
          type: 'bool',
          default: false,
          description: 'Sync tone onset with screen refresh',
          group: 'advanced',
          required: true,
        },
      ];

      this.registerComponent({
        type: 'tone',
        category: 'audio',
        parameters: toneParameters,
      });

      // --- Microphone Component (Audio Recording) ---
      const microphoneParameters: ComponentParameter[] = [
        {
          name: 'saveRecording',
          type: 'bool',
          default: true,
          description: 'Save the recording to a file',
          group: 'basic',
          required: true,
        },
        {
          name: 'outputFile',
          type: 'str',
          default: 'recording.wav',
          description: 'Filename for saved recording',
          group: 'basic',
          required: true,
        },
        {
          name: 'transcribe',
          type: 'bool',
          default: false,
          description: 'Transcribe speech to text (requires internet)',
          group: 'basic',
          required: true,
        },
        {
          name: 'stopWithRoutine',
          type: 'bool',
          default: true,
          description: 'Stop recording when routine ends',
          group: 'basic',
          required: true,
        },
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'Time to start recording (seconds)',
          group: 'timing',
          required: true,
        },
        {
          name: 'duration',
          type: 'float',
          default: -1.0,
          description: 'Recording duration (-1 for unlimited)',
          group: 'timing',
          required: true,
        },
        {
          name: 'sampleRate',
          type: 'int',
          default: 48000,
          description: 'Sample rate in Hz (48000 is recommended)',
          group: 'advanced',
          required: true,
          validation: { min: 8000, max: 192000 },
        },
        {
          name: 'channels',
          type: 'int',
          default: 2,
          description: 'Number of channels (1=mono, 2=stereo)',
          group: 'advanced',
          required: true,
          validation: { min: 1, max: 2 },
        },
        {
          name: 'maxRecordingSize',
          type: 'int',
          default: 24000,
          description: 'Maximum recording size in samples',
          group: 'advanced',
          required: true,
          validation: { min: 1000 },
        },
        {
          name: 'deviceIndex',
          type: 'int',
          default: -1,
          description: 'Microphone device index (-1 for default)',
          group: 'advanced',
          required: true,
          validation: { min: -1 },
        },
        {
          name: 'transcriptionLanguage',
          type: 'str',
          default: 'en-US',
          description: 'Language for speech transcription',
          group: 'advanced',
          required: false,
        },
      ];

      this.registerComponent({
        type: 'microphone',
        category: 'audio',
        parameters: microphoneParameters,
      });

      // ========================================================================
      // Control Flow Components
      // ========================================================================

      // Loop Component
      const loopParameters: ComponentParameter[] = [
        {
          name: 'loopType',
          type: 'select',
          default: 'random',
          description: 'Method for selecting conditions',
          group: 'basic',
          validation: {
            options: ['random', 'sequential', 'fullRandom', 'staircase', 'interleaved stairs'],
          },
          required: true,
        },
        {
          name: 'nReps',
          type: 'int',
          default: 1,
          description: 'Number of repetitions of the loop',
          group: 'basic',
          validation: { min: 1 },
          required: true,
        },
        {
          name: 'conditions',
          type: 'file',
          default: '',
          description: 'Path to conditions file (CSV/XLSX)',
          group: 'basic',
          required: false,
        },
        {
          name: 'selected',
          type: 'str',
          default: '',
          description: 'Selected conditions (e.g., "0:5" or "0,2,4")',
          group: 'basic',
          required: false,
        },
        {
          name: 'randomSeed',
          type: 'str',
          default: '',
          description: 'Seed for random number generator',
          group: 'advanced',
          required: false,
        },
        {
          name: 'isTrials',
          type: 'bool',
          default: true,
          description: 'Is this a trials loop (vs. practice)?',
          group: 'advanced',
          required: false,
        },
        {
          name: 'startEndpoints',
          type: 'tuple',
          default: [0, 1],
          description: 'Start value and end value for staircase',
          group: 'advanced',
          required: false,
        },
        {
          name: 'nUp',
          type: 'int',
          default: 1,
          description: 'Number of incorrect responses to increase difficulty',
          group: 'advanced',
          validation: { min: 1 },
          required: false,
        },
        {
          name: 'nDown',
          type: 'int',
          default: 3,
          description: 'Number of correct responses to decrease difficulty',
          group: 'advanced',
          validation: { min: 1 },
          required: false,
        },
        {
          name: 'stepType',
          type: 'select',
          default: 'lin',
          description: 'How to change the value',
          group: 'advanced',
          validation: {
            options: ['lin', 'log', 'db'],
          },
          required: false,
        },
        {
          name: 'stepSizes',
          type: 'str',
          default: '0.1',
          description: 'Step size(s) for staircase',
          group: 'advanced',
          required: false,
        },
        {
          name: 'minVal',
          type: 'float',
          default: null,
          description: 'Minimum value for staircase',
          group: 'advanced',
          required: false,
        },
        {
          name: 'maxVal',
          type: 'float',
          default: null,
          description: 'Maximum value for staircase',
          group: 'advanced',
          required: false,
        },
      ];

      this.registerComponent({
        type: 'loop',
        category: 'control',
        parameters: loopParameters,
      });

      // Routine Component
      const routineParameters: ComponentParameter[] = [
        {
          name: 'routineName',
          type: 'str',
          default: 'routine',
          description: 'Name of this routine',
          group: 'basic',
          required: true,
        },
        {
          name: 'skipIf',
          type: 'str',
          default: '',
          description: 'Condition to skip this routine (Python expression)',
          group: 'basic',
          required: false,
        },
        {
          name: 'backgroundImage',
          type: 'file',
          default: '',
          description: 'Background image file path',
          group: 'appearance',
          required: false,
        },
        {
          name: 'backgroundColor',
          type: 'color',
          default: '',
          description: 'Background color (if no image)',
          group: 'appearance',
          required: false,
        },
        {
          name: 'forceEnableScreenRefresh',
          type: 'bool',
          default: true,
          description: 'Force screen refresh every frame',
          group: 'advanced',
          required: false,
        },
        {
          name: 'maxDuration',
          type: 'float',
          default: -1.0,
          description: 'Maximum duration of routine in seconds (-1 for unlimited)',
          group: 'timing',
          validation: { min: -1 },
          required: false,
        },
        {
          name: 'forceNonSlip',
          type: 'bool',
          default: false,
          description: 'Force non-slip timing',
          group: 'advanced',
          required: false,
        },
        {
          name: 'components',
          type: 'list',
          default: [],
          description: 'Components in this routine',
          group: 'advanced',
          required: false,
        },
        {
          name: 'stopType',
          type: 'select',
          default: 'duration (s)',
          description: 'How to determine when routine ends',
          group: 'timing',
          validation: {
            options: ['duration (s)', 'frame N', 'condition'],
          },
          required: false,
        },
        {
          name: 'stopValue',
          type: 'str',
          default: '',
          description: 'Value for stop condition',
          group: 'timing',
          required: false,
        },
      ];

      this.registerComponent({
        type: 'routine',
        category: 'control',
        parameters: routineParameters,
      });

      // If Component
      const ifParameters: ComponentParameter[] = [
        {
          name: 'condition',
          type: 'str',
          default: 'True',
          description: 'Python condition to evaluate',
          group: 'basic',
          required: true,
        },
        {
          name: 'trueComponents',
          type: 'str',
          default: '',
          description: 'Components to execute if condition is True (comma-separated IDs)',
          group: 'basic',
          required: false,
        },
        {
          name: 'falseComponents',
          type: 'str',
          default: '',
          description: 'Components to execute if condition is False (comma-separated IDs)',
          group: 'basic',
          required: false,
        },
        {
          name: 'evaluateEveryFrame',
          type: 'bool',
          default: false,
          description: 'Re-evaluate condition every frame',
          group: 'basic',
          required: false,
        },
        {
          name: 'logCondition',
          type: 'bool',
          default: true,
          description: 'Log condition result to data file',
          group: 'basic',
          required: false,
        },
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'When to start checking condition (seconds)',
          group: 'timing',
          validation: { min: 0 },
          required: false,
        },
        {
          name: 'duration',
          type: 'float',
          default: -1.0,
          description: 'How long to check condition (-1 for always)',
          group: 'timing',
          validation: { min: -1 },
          required: false,
        },
      ];

      this.registerComponent({
        type: 'if',
        category: 'control',
        parameters: ifParameters,
      });

      // Code Component
      const codeParameters: ComponentParameter[] = [
        {
          name: 'codeType',
          type: 'select',
          default: 'Begin Routine',
          description: 'When to execute this code',
          group: 'basic',
          validation: {
            options: ['Begin Experiment', 'Begin Routine', 'Each Frame', 'End Routine', 'End Experiment'],
          },
          required: true,
        },
        {
          name: 'code',
          type: 'str',
          default: '# Code here',
          description: 'Python code to execute',
          group: 'basic',
          required: true,
        },
        {
          name: 'codeScope',
          type: 'select',
          default: 'local',
          description: 'Variable scope for this code',
          group: 'basic',
          validation: {
            options: ['local', 'global'],
          },
          required: false,
        },
        {
          name: 'disabled',
          type: 'bool',
          default: false,
          description: 'Disable this code block',
          group: 'basic',
          required: false,
        },
        {
          name: 'translatedCode',
          type: 'str',
          default: '',
          description: 'JavaScript translation (for online experiments)',
          group: 'advanced',
          required: false,
        },
        {
          name: 'beforeComponents',
          type: 'bool',
          default: false,
          description: 'Execute before other components',
          group: 'advanced',
          required: false,
        },
        {
          name: 'afterComponents',
          type: 'bool',
          default: false,
          description: 'Execute after other components',
          group: 'advanced',
          required: false,
        },
      ];

      this.registerComponent({
        type: 'code',
        category: 'control',
        parameters: codeParameters,
      });

      // Break Component
      const breakParameters: ComponentParameter[] = [
        {
          name: 'condition',
          type: 'str',
          default: 'False',
          description: 'Python condition to trigger break',
          group: 'basic',
          required: true,
        },
        {
          name: 'breakType',
          type: 'select',
          default: 'loop',
          description: 'What to break from',
          group: 'basic',
          validation: {
            options: ['loop', 'routine', 'experiment'],
          },
          required: true,
        },
        {
          name: 'evaluateEveryFrame',
          type: 'bool',
          default: true,
          description: 'Re-evaluate condition every frame',
          group: 'basic',
          required: false,
        },
        {
          name: 'logBreak',
          type: 'bool',
          default: true,
          description: 'Log break event to data file',
          group: 'basic',
          required: false,
        },
        {
          name: 'startTime',
          type: 'float',
          default: 0.0,
          description: 'When to start checking condition (seconds)',
          group: 'timing',
          validation: { min: 0 },
          required: false,
        },
        {
          name: 'duration',
          type: 'float',
          default: -1.0,
          description: 'How long to check condition (-1 for always)',
          group: 'timing',
          validation: { min: -1 },
          required: false,
        },
      ];

      this.registerComponent({
        type: 'break',
        category: 'control',
        parameters: breakParameters,
      });

      this.initialized = true;
    } catch (error) {
      console.error('Failed to initialize component registry:', error);
      throw error;
    }
  }

  /**
   * Register a component definition
   */
  private registerComponent(definition: Omit<ComponentDefinition, 'parameterGroups'>): void {
    // Compute parameter groups
    const parameterGroups: Record<string, ComponentParameter[]> = {};

    for (const param of definition.parameters) {
      if (!parameterGroups[param.group]) {
        parameterGroups[param.group] = [];
      }
      parameterGroups[param.group].push(param);
    }

    const fullDefinition: ComponentDefinition = {
      ...definition,
      parameterGroups: parameterGroups as Record<ParameterGroup, ComponentParameter[]>,
    };

    this.components.set(definition.type, fullDefinition);
  }

  /**
   * Get component definition by type
   */
  getComponent(type: string): ComponentDefinition | undefined {
    return this.components.get(type);
  }

  /**
   * Get all components in a category
   */
  getComponentsByCategory(category: ComponentCategory): ComponentDefinition[] {
    return Array.from(this.components.values()).filter(
      (comp) => comp.category === category
    );
  }

  /**
   * Get all registered component types
   */
  getAllTypes(): string[] {
    return Array.from(this.components.keys());
  }

  /**
   * Check if component type exists
   */
  hasComponent(type: string): boolean {
    return this.components.has(type);
  }
}

// ============================================================================
// Singleton Instance
// ============================================================================

export const componentRegistry = new ComponentRegistry();

// ============================================================================
// Helper Functions
// ============================================================================

/**
 * Get default values for a component type
 */
export function getComponentDefaults(type: string): Record<string, unknown> {
  const component = componentRegistry.getComponent(type);
  if (!component) {
    throw new Error(`Unknown component type: ${type}`);
  }

  const defaults: Record<string, unknown> = {};
  for (const param of component.parameters) {
    defaults[param.name] = param.default;
  }

  return defaults;
}

/**
 * Validate parameter value against validation rules
 */
export function validateParameterValue(
  param: ComponentParameter,
  value: unknown
): { valid: boolean; error?: string } {
  if (param.required && (value === null || value === undefined)) {
    return { valid: false, error: `${param.name} is required` };
  }

  if (!param.validation) {
    return { valid: true };
  }

  const { min, max, minLength, maxLength, options } = param.validation;

  // Numeric range validation
  if (typeof value === 'number') {
    if (min !== undefined && value < min) {
      return { valid: false, error: `Must be >= ${min}` };
    }
    if (max !== undefined && value > max) {
      return { valid: false, error: `Must be <= ${max}` };
    }
  }

  // String length validation
  if (typeof value === 'string') {
    if (minLength !== undefined && value.length < minLength) {
      return { valid: false, error: `Must be at least ${minLength} characters` };
    }
    if (maxLength !== undefined && value.length > maxLength) {
      return { valid: false, error: `Must be at most ${maxLength} characters` };
    }
  }

  // Select/enum validation
  if (options && typeof value === 'string') {
    if (!options.includes(value)) {
      return { valid: false, error: `Must be one of: ${options.join(', ')}` };
    }
  }

  return { valid: true };
}
