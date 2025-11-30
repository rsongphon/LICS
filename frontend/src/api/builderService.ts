import axios from 'axios';
import { ExperimentJSON } from '../types/psychopy';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
console.log('Builder Service API_URL:', API_URL);

const builderApi = axios.create({
    baseURL: `${API_URL}/api/v1/builder`,
});

// Add interceptor to include token if needed (reusing logic from main.tsx if possible, or just reading localStorage)
builderApi.interceptors.request.use((config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
        config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
});

export const getExperiment = async (): Promise<ExperimentJSON> => {
    const response = await builderApi.get<ExperimentJSON>('/experiment');
    return response.data;
};

export const newExperiment = async (): Promise<void> => {
    await builderApi.post('/experiment/new');
};

export const addRoutine = async (name: string): Promise<void> => {
    await builderApi.post('/routine', { name });
};

export const insertRoutineToFlow = async (routineName: string, index: number): Promise<void> => {
    await builderApi.post('/flow/insert', { routine_name: routineName, index });
};

export const addComponent = async (routineName: string, componentType: string, componentName: string): Promise<void> => {
    await builderApi.post('/component', { routine_name: routineName, component_type: componentType, component_name: componentName });
};

export const updateParam = async (routineName: string, componentName: string, paramName: string, value: any): Promise<any> => {
    const response = await builderApi.put('/param', {
        routine_name: routineName,
        component_name: componentName,
        param_name: paramName,
        value
    });
    return response.data;
};

export const compileExperiment = async (target: 'PsychoPy' | 'PsychoJS' = 'PsychoPy'): Promise<any> => {
    const response = await builderApi.post('/compile', { target });
    return response.data;
};

export const runLocalExperiment = async (): Promise<{ url: string }> => {
    const response = await axios.post(`${API_URL}/api/v1/runner/local`);
    return response.data;
};
