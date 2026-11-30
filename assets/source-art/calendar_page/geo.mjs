import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { MeshoptDecoder } from 'meshoptimizer';
import fs from 'fs';
await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder });
const doc = await io.read(process.argv[2]);
const out = {};
for (const node of doc.getRoot().listNodes()) {
  const mesh = node.getMesh(); if (!mesh) continue;
  const M = node.getWorldMatrix();
  const p = mesh.listPrimitives()[0];
  const pos = p.getAttribute('POSITION'), uv = p.getAttribute('TEXCOORD_0'), idx = p.getIndices();
  const P = [], U = [];
  const e = [0,0,0], t=[0,0];
  for (let i = 0; i < pos.getCount(); i++) { pos.getElement(i, e); const x=e[0],y=e[1],z=e[2];
    P.push([M[0]*x+M[4]*y+M[8]*z+M[12], M[1]*x+M[5]*y+M[9]*z+M[13], M[2]*x+M[6]*y+M[10]*z+M[14]]); uv.getElement(i,t); U.push([t[0],t[1]]); }
  out.P = P; out.U = U; out.I = Array.from(idx.getArray()); out.M = Array.from(M);
}
fs.writeFileSync(process.argv[3], JSON.stringify(out));
