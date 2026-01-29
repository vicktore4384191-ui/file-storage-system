import hashlib
import json
from datetime import datetime
from models import Block, db

class Blockchain:
    def __init__(self):
        self.chain = []
        # Don't load from DB during initialization
        # Will be loaded when needed within app context
    
    def load_chain_from_db(self):
        """Load blockchain from database"""
        blocks = Block.query.order_by(Block.index.asc()).all()
        if blocks:
            self.chain = []
            for block in blocks:
                block_data = {
                    'index': block.index,
                    'timestamp': block.timestamp.isoformat(),
                    'file_hash': block.file_hash,
                    'previous_hash': block.previous_hash,
                    'hash': block.hash,
                    'data': json.loads(block.data) if block.data else {}
                }
                self.chain.append(block_data)
    
    def create_genesis_block(self):
        """Create the first block in the chain"""
        genesis_block = {
            'index': 0,
            'timestamp': datetime.utcnow().isoformat(),
            'file_hash': '0',
            'previous_hash': '0',
            'data': {'message': 'Genesis Block - Blockchain Storage System Started'}
        }
        genesis_block['hash'] = self.calculate_hash(genesis_block)
        
        # Save genesis block to database
        block_record = Block(
            index=genesis_block['index'],
            timestamp=datetime.fromisoformat(genesis_block['timestamp']),
            file_hash=genesis_block['file_hash'],
            previous_hash=genesis_block['previous_hash'],
            hash=genesis_block['hash'],
            data=json.dumps(genesis_block['data'])
        )
        db.session.add(block_record)
        db.session.commit()
        
        self.chain.append(genesis_block)
        return genesis_block
    
    def calculate_hash(self, block):
        """Calculate SHA-256 hash of a block"""
        block_string = json.dumps({
            'index': block['index'],
            'timestamp': block['timestamp'],
            'file_hash': block['file_hash'],
            'previous_hash': block['previous_hash'],
            'data': block['data']
        }, sort_keys=True).encode()
        
        return hashlib.sha256(block_string).hexdigest()
    
    def get_latest_block(self):
        """Get the last block in the chain"""
        if not self.chain:
            return None
        return self.chain[-1]
    
    def add_block(self, data):
        """Add a new block to the chain"""
        if not self.chain:
            self.create_genesis_block()
        
        latest_block = self.get_latest_block()
        new_block = {
            'index': latest_block['index'] + 1,
            'timestamp': datetime.utcnow().isoformat(),
            'file_hash': data.get('file_hash', ''),
            'previous_hash': latest_block['hash'],
            'data': data
        }
        
        new_block['hash'] = self.calculate_hash(new_block)
        self.chain.append(new_block)
        
        return new_block
    
    def is_chain_valid(self):
        """Validate the entire blockchain"""
        if not self.chain:
            return True
        
        # Check genesis block
        genesis_block = self.chain[0]
        if genesis_block['index'] != 0 or genesis_block['previous_hash'] != '0':
            return False
        
        # Check all blocks
        for i in range(1, len(self.chain)):
            current_block = self.chain[i]
            previous_block = self.chain[i - 1]
            
            # Check if current block's previous hash matches previous block's hash
            if current_block['previous_hash'] != previous_block['hash']:
                return False
            
            # Check if current block's hash is correct
            calculated_hash = self.calculate_hash(current_block)
            if current_block['hash'] != calculated_hash:
                return False
        
        return True
    
    def get_block_by_hash(self, block_hash):
        """Find a block by its hash"""
        for block in self.chain:
            if block['hash'] == block_hash:
                return block
        return None
    
    def get_block_by_index(self, index):
        """Find a block by its index"""
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None
    
    def get_blocks_by_file_hash(self, file_hash):
        """Find all blocks containing a specific file hash"""
        blocks = []
        for block in self.chain:
            if block['file_hash'] == file_hash:
                blocks.append(block)
        return blocks
    
    def get_chain_stats(self):
        """Get blockchain statistics"""
        return {
            'total_blocks': len(self.chain),
            'is_valid': self.is_chain_valid(),
            'latest_block': self.get_latest_block()['index'] if self.chain else 0,
            'genesis_hash': self.chain[0]['hash'] if self.chain else None
        }
