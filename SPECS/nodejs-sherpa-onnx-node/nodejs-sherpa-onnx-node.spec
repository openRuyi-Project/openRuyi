# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-sherpa-onnx-node
Version:        1.13.8
Release:        %autorelease
Summary:        Speech-to-text, text-to-speech, speaker diarization, and speech enhancement using Next-gen Kaldi without internet connection
License:        Apache-2.0
URL:            https://github.com/csukuangfj/sherpa-onnx
VCS:            git:https://github.com/csukuangfj/sherpa-onnx.git
#!RemoteAsset:  sha256:767bc93e3171c9cb264d84ca6092c522a44530836537300f95ee6a6c1ade2ef9
Source0:        https://registry.npmjs.org/sherpa-onnx-node/-/sherpa-onnx-node-1.13.8.tgz
Provides:       npm(sherpa-onnx-node) = 1.13.8
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs

%description
Speech-to-text, text-to-speech, speaker diarization, and speech enhancement using Next-gen Kaldi without internet connection

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/sherpa-onnx-node/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/sherpa-onnx-node/package.json

%files
%{_prefix}/lib/node_modules/sherpa-onnx-node

%changelog
%autochangelog
