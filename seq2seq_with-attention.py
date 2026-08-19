# import numpy as np
# import tensorflow as tf
# from keras import layers
# from keras.models import Model
#
# class Attention(layers.Layer):
#     def __init__(self):
#         super(Attention,self).__init__()
#
#     def call(self,query,val):
#        score=tf.matmul(query,val,transpose_b=True)
#        score_sm=tf.nn.softmax(score,axis=-1)
#        sim=tf.matmul(score_sm,val)
#        return sim,score_sm

import tensorflow as tf
from keras import layers
from keras.models import Model
import numpy as np

class Attention(layers.Layer):
    def _init_(self):
        super(Attention, self)._init_()

    def call(self, query, value):
        score = tf.matmul(query, value, transpose_b=True)
        attention_weights = tf.nn.softmax(score, axis=-1)
        output = tf.matmul(attention_weights, value)
        return output, attention_weights

class Seq2SeqAttentionModel(Model):
    def _init_(self, vocab_size, embedding_dim, hidden_units):
        super(Seq2SeqAttentionModel, self)._init_()

        self.embedding = layers.Embedding(vocab_size, embedding_dim)
        self.encoder_lstm = layers.LSTM(hidden_units, return_sequences=True, return_state=True)
        self.attention = Attention()
        self.decoder_lstm = layers.LSTM(hidden_units, return_sequences=True)
        self.dense = layers.Dense(vocab_size, activation='softmax')

    def call(self, inputs):
        encoder_input, decoder_input = inputs

        # Encoder
        encoder_embedded = self.embedding(encoder_input)
        encoder_output, encoder_state_h, encoder_state_c = self.encoder_lstm(encoder_embedded)

        # Attention Mechanism
        attention_output, attention_weights = self.attention(encoder_output, encoder_output)

        # Decoder
        decoder_input_embedded = self.embedding(decoder_input)
        decoder_lstm_output = self.decoder_lstm(decoder_input_embedded, initial_state=[encoder_state_h, encoder_state_c])

        # Combine decoder output with attention output
        decoder_output = decoder_lstm_output[0] + attention_output
        output = self.dense(decoder_output)

        return output


vocab_size = 10000  # Example vocabulary size
embedding_dim = 256
hidden_units = 512

model = Seq2SeqAttentionModel(vocab_size, embedding_dim, hidden_units)

# Example input shape
encoder_input = np.random.randint(0, vocab_size, (32, 10))  # Batch of 32 sequences, each with length 10
decoder_input = np.random.randint(0, vocab_size, (32, 10))

output = model([encoder_input, decoder_input])
print(output.shape)  # Should output shape: (batch_size, sequence_length, vocab_size)

