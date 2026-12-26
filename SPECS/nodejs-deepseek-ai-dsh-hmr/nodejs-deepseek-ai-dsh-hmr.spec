# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-hmr
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Coordinated module and profile configuration hot reload
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:a8bdb618c58b3129d3d5e66eacbec98bd15610e495d68cd8c72031c64f33feff
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-hmr/-/dsh-hmr-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-hmr) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@babel/code-frame) = 7.29.20
BuildRequires:  npm(chokidar) = 5.0.0
BuildRequires:  npm(node-addon-require-builtin) = 0.1.10
BuildRequires:  npm(picomatch) = 4.0.7
BuildRequires:  npm(@deepseek-ai/schemastery) = 3.20.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
BuildRequires:  npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
BuildRequires:  npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
BuildRequires:  npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5
Requires:       npm(@babel/code-frame) = 7.29.20
Requires:       npm(chokidar) = 5.0.0
Requires:       npm(node-addon-require-builtin) = 0.1.10
Requires:       npm(picomatch) = 4.0.7
Requires:       npm(@deepseek-ai/schemastery) = 3.20.1
Requires:       npm(@deepseek-ai/cordis-plugin-timer) = 1.3.1
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-loader) = 1.2.1
Requires:       npm(@deepseek-ai/cordis-plugin-include) = 1.2.1
Requires:       npm(@deepseek-ai/dsh-app-boot) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/dsh-cmdline) = 0.3.0-rc.5

%description
Coordinated module and profile configuration hot reload

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-hmr/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-hmr/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-hmr

%changelog
%autochangelog
