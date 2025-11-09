# MinerU Project Guide: A Beginner's Tour

## Table of Contents
1. [Introduction](#introduction)
2. [Getting Started](#getting-started)
3. [Core Architecture](#core-architecture)
4. [Component Deep Dive](#component-deep-dive)
5. [Customization Guide](#customization-guide)
6. [Development Guidelines](#development-guidelines)

## Introduction
MinerU is a sophisticated document understanding system primarily focused on PDF processing. This guide will walk you through the project structure and help you understand how to customize it for your needs.

## Getting Started
Your first steps in the MinerU project should be:

1. **Project Overview**:
   - Read `README.md` for high-level understanding
   - Review documentation in `docs/en/`
   - Examine `demo/demo.py` for basic usage examples

2. **Basic Project Structure**:
```
mineru/
├── backend/      # Core processing pipeline
├── model/        # AI models for various tasks
├── utils/        # Helper functions
├── cli/          # Command-line and API interfaces
└── data/         # Data processing components
```

## Core Architecture
The project is organized into several key components:

### 1. Backend Pipeline (`mineru/backend/`)
- `pipeline/`: Main document processing workflow
- `vlm/`: Vision Language Model integration
- Handles document analysis and processing logic

### 2. Models (`mineru/model/`)
- `layout/`: Document layout analysis
- `ocr/`: Optical Character Recognition
- `table/`: Table detection and extraction
- `mfr/`: Formula recognition
- `vlm_vllm_model/`: Vision-Language model implementations

### 3. Data Processing (`mineru/data/`)
- `data_reader_writer/`: Input/output handling
- `io/`: File operations
- `utils/`: Data processing utilities

### 4. Utilities (`mineru/utils/`)
Key utility files:
- `pdf_reader.py`: PDF file handling
- `block_pre_proc.py`: Text block processing
- `block_sort.py`: Block organization
- `model_utils.py`: Model-related utilities
- `draw_bbox.py`: Visualization tools
- `language.py`: Language detection and processing

### 5. Client Interfaces (`mineru/cli/`)
Different ways to interact with MinerU:
- `client.py`: Basic client implementation
- `fast_api.py`: REST API
- `gradio_app.py`: Web interface
- `vlm_vllm_server.py`: Vision-Language model server

## Component Deep Dive

### Backend Pipeline
The backend is the core of MinerU, handling:
- Document processing workflow
- Integration of different models
- Coordination between components

### Model System
Models are organized by function:
- Layout analysis for document structure
- OCR for text extraction
- Table detection and processing
- Formula recognition
- Vision-Language model integration

### Data Processing System
Handles all data-related operations:
- File I/O operations
- Data format conversions
- Utility functions for data manipulation

## Customization Guide

### 1. Model Customization
To customize or add new models:
1. Navigate to `mineru/model/`
2. Study existing model implementations
3. Follow the modular architecture pattern
4. Add new model classes as needed

### 2. Pipeline Customization
To modify the processing pipeline:
1. Examine `mineru/backend/pipeline/`
2. Understand the existing workflow
3. Add or modify pipeline steps
4. Integrate new features

### 3. Interface Customization
To create new interfaces:
1. Check existing implementations in `mineru/cli/`
2. Choose appropriate interface type
3. Implement new interface following patterns
4. Test thoroughly

## Development Guidelines

### Best Practices
1. **Start Small**:
   - Begin with the demo
   - Make small modifications first
   - Test changes incrementally

2. **Documentation**:
   - Keep documentation updated
   - Comment code changes
   - Follow existing patterns

3. **Testing**:
   - Use demo scripts for testing
   - Verify changes thoroughly
   - Test edge cases

### Development Workflow
1. Set up development environment
2. Run and understand the demo
3. Make incremental changes
4. Test thoroughly
5. Document modifications

### Using Docker
- Docker configurations are in the `docker/` directory
- Use Docker for consistent development environment
- Follow Docker setup instructions in documentation

## Conclusion
MinerU's modular architecture makes it adaptable to various needs. Start with small changes and gradually work up to more complex customizations. Always test thoroughly and maintain documentation for your changes.

For specific customization needs:
1. Identify the component to modify
2. Study the existing implementation
3. Make incremental changes
4. Test thoroughly
5. Document your modifications

Remember to check the official documentation and join the community channels for support and updates.