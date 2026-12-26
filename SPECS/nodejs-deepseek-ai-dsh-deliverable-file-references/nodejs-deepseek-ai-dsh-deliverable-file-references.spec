# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: chainsx <chainsx@outlook.com>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           nodejs-deepseek-ai-dsh-deliverable-file-references
Version:        0.3.0~rc.5
Release:        %autorelease
Summary:        Shared model guidance for file links and deliverables across DeepSeek Harness hosts
License:        MIT
URL:            https://github.com/deepseek-ai/deepseek-harness
VCS:            git:https://github.com/deepseek-ai/deepseek-harness.git
#!RemoteAsset:  sha256:ca63433b93c7e893c4375f929cc3861b3a54e32923478f76a31f7d09175d84f8
Source0:        https://registry.npmjs.org/@deepseek-ai/dsh-deliverable-file-references/-/dsh-deliverable-file-references-0.3.0-rc.5.tgz
Provides:       npm(@deepseek-ai/dsh-deliverable-file-references) = 0.3.0-rc.5
BuildArch:      noarch

BuildRequires:  nodejs
Requires:       nodejs
BuildRequires:  npm(@deepseek-ai/cordis) = 4.2.1
BuildRequires:  npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5
Requires:       npm(@deepseek-ai/cordis) = 4.2.1
Requires:       npm(@deepseek-ai/dsh-system-prompt) = 0.3.0-rc.5

%description
Shared model guidance for file links and deliverables across DeepSeek Harness hosts

%prep
mkdir -p package
tar -xzf %{SOURCE0} -C package --strip-components=1
cd package

%build

%install
install -d -m 0755 %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai
cp -a package/. %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deliverable-file-references/

%check
test -f %{buildroot}%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deliverable-file-references/package.json

%files
%{_prefix}/lib/node_modules/@deepseek-ai/dsh-deliverable-file-references

%changelog
%autochangelog
