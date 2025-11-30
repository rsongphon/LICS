import { create } from 'zustand';
import { ExperimentJSON } from '../types/psychopy';
import * as builderApi from '../api/builderService';

interface BuilderState {
  experiment: ExperimentJSON | null;
  isLoading: boolean;
  error: string | null;

  fetchExperiment: () => Promise<void>;
  createExperiment: () => Promise<void>;
  addRoutine: (name: string) => Promise<void>;
  insertRoutineToFlow: (routineName: string, index: number) => Promise<void>;
  addComponent: (routineName: string, componentType: string, componentName: string) => Promise<void>;
  updateParam: (routineName: string, componentName: string, paramName: string, value: any) => Promise<void>;

  activeRoutine: string | null;
  setActiveRoutine: (name: string) => void;
  activeComponent: { routine: string; name: string } | null;
  setActiveComponent: (routine: string | null, name: string | null) => void;
}

export const useBuilderStore = create<BuilderState>((set, get) => ({
  experiment: null,
  isLoading: false,
  error: null,
  activeRoutine: null,
  activeComponent: null,

  setActiveRoutine: (name) => {
    console.log('Setting active routine:', name);
    set({ activeRoutine: name });
  },
  setActiveComponent: (routine, name) => {
    if (routine && name) {
      set({ activeComponent: { routine, name } });
    } else {
      set({ activeComponent: null });
    }
  },

  fetchExperiment: async () => {
    set({ isLoading: true, error: null });
    try {
      const experiment = await builderApi.getExperiment();
      // Set default active routine if none selected
      const currentActive = get().activeRoutine;
      let newActive = currentActive;
      if (!newActive && experiment.flow && experiment.flow.length > 0) {
        // Find first routine
        const firstRoutine = experiment.flow.find(f => f.type === 'Routine');
        if (firstRoutine) newActive = firstRoutine.name;
      }
      set({ experiment, isLoading: false, activeRoutine: newActive });
    } catch (error) {
      console.error(error);
      set({ error: 'Failed to fetch experiment', isLoading: false });
    }
  },

  createExperiment: async () => {
    set({ isLoading: true, error: null });
    try {
      await builderApi.newExperiment();
      await get().fetchExperiment();
    } catch (error) {
      console.error(error);
      set({ error: 'Failed to create experiment', isLoading: false });
    }
  },

  addRoutine: async (name) => {
    try {
      await builderApi.addRoutine(name);
      await get().fetchExperiment();
    } catch (error) {
      console.error(error);
      set({ error: 'Failed to add routine' });
    }
  },

  insertRoutineToFlow: async (routineName, index) => {
    try {
      await builderApi.insertRoutineToFlow(routineName, index);
      await get().fetchExperiment();
    } catch (error) {
      console.error(error);
      set({ error: 'Failed to insert routine to flow' });
    }
  },

  addComponent: async (routineName, componentType, componentName) => {
    try {
      await builderApi.addComponent(routineName, componentType, componentName);
      await get().fetchExperiment();
    } catch (error) {
      console.error(error);
      set({ error: 'Failed to add component' });
    }
  },

  updateParam: async (routineName, componentName, paramName, value) => {
    try {
      await builderApi.updateParam(routineName, componentName, paramName, value);
      // Optimistic update could be done here, but for now just refetch
      await get().fetchExperiment();
    } catch (error) {
      console.error(error);
      set({ error: 'Failed to update parameter' });
    }
  },
}));
